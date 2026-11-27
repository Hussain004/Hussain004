#!/usr/bin/env python3
"""Generate the animated mission-control assets for the profile README."""

from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"

FONTS = (ASSETS / "mc-fonts.css").read_text()

BASE_STYLE = """
<style>
$FONTS
.mono{font-family:'HF Mono',Menlo,Consolas,monospace}
.sans{font-family:'HF Sans','Segoe UI',Helvetica,Arial,sans-serif}
.serif{font-family:'HF Serif',Georgia,serif}
</style>
"""

HERO = """<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1100 430" width="1100" height="430">
$STYLE
<defs>
  <linearGradient id="gold" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#f7e9cd"/>
    <stop offset="0.48" stop-color="#d9b77e"/>
    <stop offset="1" stop-color="#a9814e"/>
  </linearGradient>
  <radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0" stop-color="#d9b77e" stop-opacity="0.16"/>
    <stop offset="1" stop-color="#d9b77e" stop-opacity="0"/>
  </radialGradient>
  <pattern id="grid" width="38" height="38" patternUnits="userSpaceOnUse">
    <path d="M38 0H0V38" fill="none" stroke="#2b2620" stroke-width="1" opacity="0.6"/>
  </pattern>
  <linearGradient id="sweep" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#d9b77e" stop-opacity="0"/>
    <stop offset="1" stop-color="#d9b77e" stop-opacity="0.24"/>
  </linearGradient>
  <clipPath id="mapClip"><rect x="600" y="56" width="456" height="292" rx="14"/></clipPath>
  <clipPath id="tickerClip"><rect x="0" y="356" width="1100" height="74"/></clipPath>
</defs>

<rect width="1100" height="430" rx="18" fill="#0d0b09"/>
<rect width="1100" height="356" fill="url(#grid)" opacity="0.55"/>
<circle cx="850" cy="190" r="330" fill="url(#glow)"/>

<g class="mono" font-size="11" fill="#6f675d">
  <text x="18" y="30">SYS / 001</text>
  <text x="1070" y="30" text-anchor="end">LUMS / NARL</text>
  <path d="M18 40h30M18 40v18M1082 40h-30M1082 40v18" stroke="#4a4136" fill="none"/>
</g>

<circle cx="50" cy="70" r="4" fill="#c98a96">
  <animate attributeName="opacity" values="1;0.25;1" dur="2.4s" repeatCount="indefinite"/>
</circle>
<text x="64" y="75" class="mono" font-size="14" letter-spacing="3" fill="#d9b77e">FIELD NOTES / MISSION CONTROL</text>

<text x="48" y="164" class="serif" font-size="72" letter-spacing="-1" fill="url(#gold)">Hussain Habib</text>
<text x="50" y="204" class="sans" font-weight="600" font-size="25" fill="#f4eee3">Perception engineer</text>
<text x="50" y="234" class="mono" font-size="17" fill="#a79d8e">Robots, fields, and the space between paper and reality</text>
<rect x="1002" y="184" width="2" height="20" fill="#c98a96">
  <animate attributeName="opacity" values="1;0;1" dur="1.2s" repeatCount="indefinite"/>
</rect>

<g class="mono" font-size="14">
  <rect x="48" y="262" width="150" height="32" rx="16" fill="#19140f" stroke="#4a4136"/>
  <text x="123" y="283" text-anchor="middle" fill="#d9b77e">CS + Robotics</text>
  <rect x="210" y="262" width="132" height="32" rx="16" fill="#19140f" stroke="#4a4136"/>
  <text x="276" y="283" text-anchor="middle" fill="#d9b77e">Research @ NARL</text>
  <rect x="354" y="262" width="190" height="32" rx="16" fill="#19140f" stroke="#4a4136"/>
  <text x="449" y="283" text-anchor="middle" fill="#d9b77e">Grad, Fall 2027</text>
</g>

<g class="mono" font-size="14" fill="#8c8374">
  <text x="48" y="326"><tspan fill="#d9b77e">01</tspan>  journal paper, field phenotyping</text>
  <text x="48" y="348"><tspan fill="#d9b77e">02</tspan>  manuscripts under review at ICRA 2027</text>
</g>

<rect x="600" y="56" width="456" height="292" rx="14" fill="#15110d" stroke="#3a3229"/>
<g clip-path="url(#mapClip)">
  <rect x="600" y="56" width="456" height="292" fill="url(#grid)" opacity="0.5"/>

  <g fill="none" stroke="#4a4136" stroke-width="1.4">
    <rect x="622" y="88" width="112" height="72" rx="4"/>
    <rect x="742" y="88" width="96" height="72" rx="4"/>
    <rect x="846" y="88" width="188" height="72" rx="4"/>
    <rect x="622" y="168" width="140" height="54" rx="4"/>
    <rect x="770" y="168" width="264" height="54" rx="4"/>
  </g>
  <g class="mono" font-size="11" fill="#756c60">
    <text x="632" y="103">LAB A</text>
    <text x="752" y="103">LAB B</text>
    <text x="856" y="103">OFFICE</text>
    <text x="632" y="183">SEARCH</text>
    <text x="780" y="183">FIELD ROW</text>
  </g>

  <g stroke="#6c634f" stroke-width="1" opacity="0.55">
    <path d="M622 238v88M658 238v88M694 238v88M730 238v88M766 238v88M802 238v88M838 238v88M874 238v88M910 238v88M946 238v88M982 238v88M1018 238v88M1054 238v88"/>
    <path d="M622 262h432M622 292h432M622 322h432"/>
  </g>

  <path id="dronePath" d="M618 122 C700 84, 790 112, 860 92 S980 84, 1040 112" fill="none" stroke="#d9b77e" stroke-width="1.6" stroke-dasharray="7 9" opacity="0.85">
    <animate attributeName="stroke-dashoffset" from="64" to="0" dur="5s" repeatCount="indefinite"/>
  </path>
  <g fill="#c98a96">
    <circle r="4">
      <animateMotion dur="13s" repeatCount="indefinite" rotate="auto">
        <mpath xlink:href="#dronePath"/>
      </animateMotion>
    </circle>
  </g>

  <g>
    <path d="M842 226 L842 96 A130 130 0 0 1 958 156 Z" fill="url(#sweep)">
      <animateTransform attributeName="transform" type="rotate" from="0 842 226" to="360 842 226" dur="10s" repeatCount="indefinite"/>
    </path>
    <circle cx="842" cy="226" r="130" fill="none" stroke="#3a3229" stroke-width="1"/>
    <circle cx="842" cy="226" r="88" fill="none" stroke="#3a3229" stroke-width="1" opacity="0.6"/>
    <circle cx="842" cy="226" r="3" fill="#d9b77e"/>
  </g>

  <g fill="none" stroke="#c98a96" stroke-width="1.4" opacity="0.75">
    <path d="M640 288 L712 268 L780 296 L842 226" stroke-dasharray="5 7">
      <animate attributeName="stroke-dashoffset" from="48" to="0" dur="4s" repeatCount="indefinite"/>
    </path>
    <path d="M1010 284 L940 262 L892 296 L842 226" stroke-dasharray="5 7">
      <animate attributeName="stroke-dashoffset" from="48" to="0" dur="4.6s" repeatCount="indefinite"/>
    </path>
  </g>

  <g>
    <circle r="5" fill="#f4eee3">
      <animate attributeName="cx" values="640;690;745;780;820;780;745;690;640" dur="11s" repeatCount="indefinite"/>
      <animate attributeName="cy" values="288;272;286;296;250;296;286;272;288" dur="11s" repeatCount="indefinite"/>
    </circle>
    <circle r="5" fill="#d9b77e">
      <animate attributeName="cx" values="1010;970;930;892;860;892;930;970;1010" dur="13s" repeatCount="indefinite"/>
      <animate attributeName="cy" values="284;270;292;296;250;296;292;270;284" dur="13s" repeatCount="indefinite"/>
    </circle>
    <circle r="5" fill="#c98a96">
      <animate attributeName="cx" values="712;770;842;900;842;770;712" dur="9s" repeatCount="indefinite"/>
      <animate attributeName="cy" values="268;250;226;264;226;250;268" dur="9s" repeatCount="indefinite"/>
    </circle>
  </g>

  <g class="mono" font-size="11" fill="#a79d8e">
    <text x="622" y="345">BELIEF</text>
    <rect x="682" y="334" width="92" height="10" rx="5" fill="#2b2620"/>
    <rect x="682" y="334" width="92" height="10" rx="5" fill="#d9b77e">
      <animate attributeName="width" values="54;92;78;92" dur="7s" repeatCount="indefinite"/>
    </rect>
    <text x="784" y="345">0.983</text>
    <text x="856" y="345">LINK</text>
    <circle cx="900" cy="340" r="3" fill="#c98a96">
      <animate attributeName="opacity" values="1;0.2;1" dur="1.8s" repeatCount="indefinite"/>
    </circle>
  </g>
</g>

<rect x="0" y="356" width="1100" height="74" fill="#100d0a"/>
<path d="M0 356h1100" stroke="#3a3229"/>
<g clip-path="url(#tickerClip)">
  <g class="mono" font-size="16" fill="#a79d8e">
    <g>
      <animateTransform attributeName="transform" type="translate" from="0 0" to="-1120 0" dur="34s" repeatCount="indefinite"/>
      <text x="24" y="400">NOW: multi-robot semantic navigation  /  JEPA world models for plant growth  /  ROS 2 and Nav2  /  diagnose before patching  /  measure the constraint</text>
    </g>
    <g>
      <animateTransform attributeName="transform" type="translate" from="1120 0" to="0 0" dur="34s" repeatCount="indefinite"/>
      <text x="24" y="400">NOW: multi-robot semantic navigation  /  JEPA world models for plant growth  /  ROS 2 and Nav2  /  diagnose before patching  /  measure the constraint</text>
    </g>
  </g>
  <text x="24" y="423" class="mono" font-size="11" fill="#6f675d">PERCEPTION OUTSIDE THE LAB  /  FIELD TESTED  /  BUILT ON CONSUMER HARDWARE</text>
</g>
</svg>
"""

NOW = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 210" width="1100" height="210">
$STYLE
<defs>
  <pattern id="nowGrid" width="34" height="34" patternUnits="userSpaceOnUse">
    <path d="M34 0H0V34" fill="none" stroke="#2b2620" opacity="0.5"/>
  </pattern>
  <clipPath id="nowClip"><rect x="0" y="0" width="1100" height="210" rx="16"/></clipPath>
</defs>
<g clip-path="url(#nowClip)">
  <rect width="1100" height="210" fill="#0d0b09"/>
  <rect width="1100" height="210" fill="url(#nowGrid)" opacity="0.5"/>
  <text x="32" y="42" class="mono" font-size="14" letter-spacing="2" fill="#d9b77e">STATUS / LIVE</text>
  <text x="198" y="42" class="mono" font-size="14" fill="#756c60">$$ ./now --verbose</text>
  <rect x="365" y="29" width="2" height="17" fill="#c98a96">
    <animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/>
  </rect>

  <g>
    <rect x="0" y="0" width="150" height="210" fill="#d9b77e" opacity="0.05">
      <animate attributeName="x" values="-180;1100" dur="11s" repeatCount="indefinite"/>
    </rect>
  </g>

  <g>
    <rect x="32" y="64" width="330" height="112" rx="12" fill="#15110d" stroke="#3a3229"/>
    <circle cx="52" cy="88" r="3" fill="#c98a96">
      <animate attributeName="opacity" values="1;0.25;1" dur="2.2s" repeatCount="indefinite"/>
    </circle>
    <text x="64" y="93" class="mono" font-size="13" letter-spacing="2" fill="#d9b77e">BUILDING</text>
    <text x="52" y="126" class="sans" font-size="18" fill="#f4eee3">Hive-Nav, three robots in the loop</text>
    <text x="52" y="154" class="mono" font-size="14" fill="#a79d8e">AgriJEPA, plant growth world models</text>
  </g>

  <g>
    <rect x="386" y="64" width="330" height="112" rx="12" fill="#15110d" stroke="#3a3229"/>
    <circle cx="406" cy="88" r="3" fill="#d9b77e">
      <animate attributeName="opacity" values="1;0.25;1" dur="2.6s" repeatCount="indefinite"/>
    </circle>
    <text x="418" y="93" class="mono" font-size="13" letter-spacing="2" fill="#d9b77e">LEARNING</text>
    <text x="406" y="126" class="sans" font-size="18" fill="#f4eee3">Spatiotemporal models</text>
    <text x="406" y="154" class="mono" font-size="14" fill="#a79d8e">Graph neural networks, uncertainty</text>
  </g>

  <g>
    <rect x="740" y="64" width="328" height="112" rx="12" fill="#15110d" stroke="#3a3229"/>
    <circle cx="760" cy="88" r="3" fill="#f4eee3">
      <animate attributeName="opacity" values="1;0.25;1" dur="3s" repeatCount="indefinite"/>
    </circle>
    <text x="772" y="93" class="mono" font-size="13" letter-spacing="2" fill="#d9b77e">ASK ME ABOUT</text>
    <text x="760" y="126" class="sans" font-size="18" fill="#f4eee3">ROS 1 and ROS 2, field robotics</text>
    <text x="760" y="154" class="mono" font-size="14" fill="#a79d8e">Cheap sensors, stubborn constraints</text>
  </g>
</g>
</svg>
"""

WORK = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 420" width="1100" height="420">
$STYLE
<defs>
  <clipPath id="workClip"><rect x="0" y="0" width="1100" height="420" rx="18"/></clipPath>
</defs>
<g clip-path="url(#workClip)">
  <rect width="1100" height="420" fill="#0d0b09"/>
  <text x="32" y="38" class="mono" font-size="14" letter-spacing="3" fill="#d9b77e">FIELD NOTES / THREE EXPERIMENTS</text>
  <text x="1068" y="38" text-anchor="end" class="mono" font-size="13" fill="#756c60">each one started with a method that failed</text>

  <g transform="translate(24,62)">
    <rect width="336" height="330" rx="14" fill="#15110d" stroke="#3a3229"/>
    <text x="22" y="32" class="mono" font-size="13" letter-spacing="2" fill="#d9b77e">01 / FIELD</text>
    <text x="22" y="64" class="sans" font-weight="600" font-size="23" fill="#f4eee3">UAV phenotyping</text>
    <g transform="translate(22,82)">
      <rect width="292" height="116" rx="8" fill="#100d0a" stroke="#2b2620"/>
      <g stroke="#6c634f" stroke-width="1.4" opacity="0.9">
        <path d="M24 16v84M58 16v84M92 16v84M126 16v84M160 16v84M194 16v84M228 16v84M262 16v84"/>
      </g>
      <path d="M18 40 C80 22, 150 56, 274 30" fill="none" stroke="#d9b77e" stroke-width="1.6" stroke-dasharray="6 7">
        <animate attributeName="stroke-dashoffset" from="52" to="0" dur="4s" repeatCount="indefinite"/>
      </path>
      <circle r="4" fill="#c98a96">
        <animateMotion dur="8s" repeatCount="indefinite">
          <mpath href="#uavPath"/>
        </animateMotion>
      </circle>
      <path id="uavPath" d="M18 40 C80 22, 150 56, 274 30" fill="none" stroke="none"/>
      <rect x="18" y="16" width="4" height="84" fill="#d9b77e" opacity="0.35">
        <animate attributeName="x" values="18;282;18" dur="7s" repeatCount="indefinite"/>
      </rect>
      <text x="20" y="110" class="mono" font-size="11" fill="#756c60">6 M DETAIL / 10 M MODEL</text>
    </g>
    <text x="22" y="244" class="sans" font-weight="600" font-size="40" fill="#d9b77e">94.95%</text>
    <text x="22" y="276" class="mono" font-size="14" fill="#a79d8e">plant counting, no RTK-GPS</text>
    <text x="22" y="300" class="mono" font-size="14" fill="#a79d8e">and no ground markers</text>
  </g>

  <g transform="translate(378,62)">
    <rect width="336" height="330" rx="14" fill="#15110d" stroke="#3a3229"/>
    <text x="22" y="32" class="mono" font-size="13" letter-spacing="2" fill="#d9b77e">02 / TEAM</text>
    <text x="22" y="64" class="sans" font-weight="600" font-size="23" fill="#f4eee3">Hive-Nav</text>
    <g transform="translate(22,82)">
      <rect width="292" height="116" rx="8" fill="#100d0a" stroke="#2b2620"/>
      <g stroke="#5c5347" stroke-width="1.2" opacity="0.8">
        <path d="M146 58L48 30M146 58L48 92M146 58L244 30M146 58L244 92"/>
        <circle cx="146" cy="58" r="30" fill="none"/>
      </g>
      <g>
        <circle cx="48" cy="30" r="6" fill="#f4eee3"/>
        <circle cx="48" cy="92" r="6" fill="#d9b77e"/>
        <circle cx="244" cy="30" r="6" fill="#c98a96"/>
        <circle cx="244" cy="92" r="6" fill="#a79d8e"/>
        <circle cx="146" cy="58" r="7" fill="#d9b77e">
          <animate attributeName="opacity" values="1;0.5;1" dur="2.4s" repeatCount="indefinite"/>
        </circle>
      </g>
      <g class="mono" font-size="10" fill="#756c60">
        <text x="28" y="112">ROBOT 01</text>
        <text x="212" y="112">ROBOT 03</text>
      </g>
      <g fill="#d9b77e">
        <rect x="176" y="24" width="80" height="7" rx="3" opacity="0.35"/>
        <rect x="176" y="24" width="80" height="7" rx="3">
          <animate attributeName="width" values="40;80;66;80" dur="5s" repeatCount="indefinite"/>
        </rect>
      </g>
    </g>
    <text x="22" y="244" class="sans" font-weight="600" font-size="40" fill="#d9b77e">98.3%</text>
    <text x="22" y="276" class="mono" font-size="14" fill="#a79d8e">room accuracy with three robots</text>
    <text x="22" y="300" class="mono" font-size="14" fill="#a79d8e">up from 88.3% on one visit</text>
  </g>

  <g transform="translate(732,62)">
    <rect width="336" height="330" rx="14" fill="#15110d" stroke="#3a3229"/>
    <text x="22" y="32" class="mono" font-size="13" letter-spacing="2" fill="#d9b77e">03 / FUSION</text>
    <text x="22" y="64" class="sans" font-weight="600" font-size="23" fill="#f4eee3">FARMS</text>
    <g transform="translate(22,82)">
      <rect width="292" height="116" rx="8" fill="#100d0a" stroke="#2b2620"/>
      <g fill="none" stroke="#6c634f" stroke-width="1.2">
        <rect x="24" y="18" width="58" height="34" rx="3"/>
        <rect x="90" y="18" width="58" height="34" rx="3"/>
        <rect x="156" y="18" width="58" height="34" rx="3"/>
        <rect x="222" y="18" width="46" height="34" rx="3"/>
        <rect x="24" y="60" width="58" height="34" rx="3"/>
        <rect x="90" y="60" width="58" height="34" rx="3"/>
        <rect x="156" y="60" width="58" height="34" rx="3"/>
        <rect x="222" y="60" width="46" height="34" rx="3"/>
      </g>
      <g fill="#d9b77e" opacity="0.18">
        <rect x="24" y="18" width="58" height="34" rx="3">
          <animate attributeName="opacity" values="0.05;0.32;0.05" dur="4.8s" repeatCount="indefinite"/>
        </rect>
        <rect x="156" y="60" width="58" height="34" rx="3">
          <animate attributeName="opacity" values="0.32;0.05;0.32" dur="4.8s" repeatCount="indefinite"/>
        </rect>
      </g>
      <path d="M18 100 A130 90 0 0 1 274 100" fill="none" stroke="#c98a96" stroke-width="1.4" stroke-dasharray="4 6">
        <animate attributeName="stroke-dashoffset" from="40" to="0" dur="3.6s" repeatCount="indefinite"/>
      </path>
      <text x="20" y="112" class="mono" font-size="11" fill="#756c60">RGB + LIDAR / 16 PLOTS</text>
    </g>
    <text x="22" y="244" class="sans" font-weight="600" font-size="40" fill="#d9b77e">0.867</text>
    <text x="22" y="276" class="mono" font-size="14" fill="#a79d8e">median IoU, plot recovery</text>
    <text x="22" y="300" class="mono" font-size="14" fill="#a79d8e">across a full wheat season</text>
  </g>
</g>
</svg>
"""

STACK = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 110" width="1100" height="110">
$STYLE
<defs><clipPath id="stackClip"><rect x="0" y="0" width="1100" height="110" rx="14"/></clipPath></defs>
<g clip-path="url(#stackClip)">
  <rect width="1100" height="110" fill="#0d0b09"/>
  <rect x="0" y="0" width="170" height="110" fill="#d9b77e" opacity="0.06">
    <animate attributeName="x" values="-190;1100" dur="9s" repeatCount="indefinite"/>
  </rect>
  <text x="32" y="38" class="mono" font-size="14" letter-spacing="3" fill="#d9b77e">TOOLKIT / DAILY DRIVERS</text>
  <g class="mono" font-size="14" fill="#f4eee3">
$CHIPS
  </g>
  <text x="1068" y="96" text-anchor="end" class="mono" font-size="12" fill="#756c60">the stack is a means, the field is the test</text>
</g>
</svg>
"""

FOOTER = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 80" width="1100" height="80">
$STYLE
<rect width="1100" height="80" rx="14" fill="#0d0b09"/>
<path d="M40 30H1060" stroke="#4a4136" stroke-width="1.4" stroke-dasharray="5 9">
  <animate attributeName="stroke-dashoffset" from="0" to="-56" dur="4s" repeatCount="indefinite"/>
</path>
<circle r="3.5" fill="#c98a96">
  <animateMotion path="M40,30 L1060,30" dur="10s" repeatCount="indefinite"/>
</circle>
<text x="550" y="62" text-anchor="middle" class="mono" font-size="13" fill="#756c60">HUSSAIN HABIB  /  LUMS  /  PERCEPTION OUTSIDE THE LAB</text>
</svg>
"""


def chips() -> str:
    labels = [
        "Python", "C++", "TypeScript", "ROS 2", "Nav2", "PyTorch",
        "OpenCV", "Three.js", "Git", "Linux",
    ]
    widths = [len(label) * 9 + 30 for label in labels]
    x = 32.0
    out = []
    for label, width in zip(labels, widths):
        out.append(
            f'    <rect x="{x:.0f}" y="56" width="{width}" height="34" rx="17" fill="#15110d" stroke="#4a4136"/>'
        )
        out.append(
            f'    <text x="{x + width / 2:.0f}" y="78" text-anchor="middle" fill="#d9b77e">{label}</text>'
        )
        x += width + 12
    return "\n".join(out)


def render(name: str, template: str, **values: str) -> None:
    svg = Template(template).substitute(STYLE=BASE_STYLE.replace("$FONTS", FONTS), **values)
    (ASSETS / name).write_text(svg)
    print(f"wrote {name} ({len(svg)} bytes)")


def main() -> None:
    render("mc-hero.svg", HERO)
    render("mc-now.svg", NOW)
    render("mc-work.svg", WORK)
    render("mc-stack.svg", STACK, CHIPS=chips())
    render("mc-footer.svg", FOOTER)


if __name__ == "__main__":
    main()
