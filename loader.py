#!/usr/bin/env python3
import sys
import yaml
import subprocess

def build_js(cfg):
    f = cfg["features"]
    o = cfg["offsets"]

    js = f"""// Auto-generated
const CONFIG = {{
    speed: {str(f['speed']['enabled']).lower()},
    speedMultiplier: {f['speed']['multiplier']},
    aimbot: {str(f['aimbot']['enabled']).lower()},
    aimFov: {f['aimbot']['fov']},
    aimSmooth: {f['aimbot']['smooth']},
    headOnly: {str(f['aimbot']['head_only']).lower()},
    wallhack: {str(f['wallhack']['enabled']).lower()},
    shootThroughWalls: {str(f['shoot_through_walls']['enabled']).lower()}
}};

Java.perform(function () {{
    const lib = Process.findModuleByName("libil2cpp.so");
    if (!lib) {{ console.log("[!] libil2cpp.so not loaded"); return; }}
    const base = lib.base;

    Interceptor.attach(base.add({o['get_speed']}), {{
        onLeave: function (r) {{ if (r && !r.isNull()) r.replace(r.toFloat() * CONFIG.speedMultiplier); }}
    }});
    Interceptor.attach(base.add({o['raycast']}), {{
        onLeave: function (r) {{ if (CONFIG.shootThroughWalls) r.replace(ptr(0)); }}
    }});
    Interceptor.attach(base.add({o['is_visible']}), {{
        onLeave: function (r) {{ if (CONFIG.wallhack) r.replace(ptr(1)); }}
    }});
    Interceptor.attach(base.add({o['look_at']}), {{
        onEnter: function (a) {{ if (CONFIG.aimbot) this.t = a[1]; }}
    }});
    console.log("[+] hooks installed");

    rpc.exports = {{
        aim:    function (on) {{ CONFIG.aimbot = !!on; return CONFIG.aimbot; }},
        speed:  function (on) {{ CONFIG.speed = !!on; return CONFIG.speed; }},
        wall:   function (on) {{ CONFIG.wallhack = !!on; return CONFIG.wallhack; }},
        shoot:  function (on) {{ CONFIG.shootThroughWalls = !!on; return CONFIG.shootThroughWalls; }},
        status: function () {{ return CONFIG; }}
    }};
}});
"""
    with open(cfg["script"], "w") as fp:
        fp.write(js)
    print(f"[+] wrote {cfg['script']}")

def main():
    cfg_path = sys.argv[1] if len(sys.argv) > 1 else "config.yaml"
    with open(cfg_path) as fp:
        cfg = yaml.safe_load(fp)
    build_js(cfg)
    print(f"[*] attach {cfg['package']}...")
    subprocess.run(["frida", "-U", "-f", cfg["package"], "-l", cfg["script"], "--no-pause"])

if __name__ == "__main__":
    main()
  
