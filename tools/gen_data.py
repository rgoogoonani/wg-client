#!/usr/bin/env python3
"""Generates the shared data files that both WG Client apps download:

  game-servers.json  game ping targets (schema v1, see README.md)
  iran-ips.txt       Iranian IP ranges for "Iranian sites direct"

Usage:
  python3 tools/gen_data.py games
  python3 tools/gen_data.py iran IPV4_FILE IPV6_FILE
      (ipverse/rir-ip country/ir/ipv4-aggregated.txt and ipv6-aggregated.txt)

Target notes:
  official  the publisher documents this host/IP for ping tests
  approx    same-city cloud beacon: the publisher does not publish its game
            servers, which run in (or next to) this city; good for comparing
            configs, may differ from the in-game number by a few ms
  login     the game's login/dispatch server for that region (the match or
            world server is elsewhere in the same region)
"""
import ipaddress
import json
import sys
from datetime import date

UPDATED = date.today().isoformat()

# --- reusable same-city probes -------------------------------------------

def aws(region, beacon=True, ec2=True):
    """Amazon GameLift UDP ping beacon (+ICMP) and the regional EC2 API (TCP 443)."""
    out = []
    if beacon:
        out.append({"host": f"gamelift-ping.{region}.api.aws", "udpEcho": 7770, "icmp": True, "note": "approx"})
    if ec2:
        out.append({"host": f"ec2.{region}.amazonaws.com", "tcpPorts": [443], "icmp": False, "note": "approx"})
    return out


def aws_local(zone, parent):
    """AWS Local Zone beacon (no IPv6, no regional API)."""
    return [{"host": f"gamelift-ping-{zone}.{parent}.api.aws", "udpEcho": 7770, "icmp": True, "note": "approx"}]


def tencent(region):
    """Tencent Cloud COS regional endpoint (TCP 443 + ICMP)."""
    return [{"host": f"cos.{region}.myqcloud.com", "tcpPorts": [443], "icmp": True, "note": "approx"}]


def ips(*addrs, tcp=None, note="official"):
    return [dict({"host": a, "icmp": True, "note": note}, **({"tcpPorts": tcp} if tcp else {})) for a in addrs]


def epic(*subs):
    # Epic documents these for ICMP ping tests (Fortnite latency help article).
    return [{"host": f"ping-{s}.ds.on.epicgames.com", "icmp": True, "note": "official"} for s in subs]


CITY = {
    "frankfurt": ("Frankfurt", "فرانکفورت", aws("eu-central-1")),
    "stockholm": ("Stockholm", "استکهلم", aws("eu-north-1")),
    "london": ("London", "لندن", aws("eu-west-2")),
    "ireland": ("Ireland", "ایرلند", aws("eu-west-1")),
    "paris": ("Paris", "پاریس", aws("eu-west-3")),
    "milan": ("Milan", "میلان", aws("eu-south-1")),
    "spain": ("Spain", "اسپانیا", aws("eu-south-2")),
    "bahrain": ("Bahrain", "بحرین", aws("me-south-1")),
    "uae": ("UAE", "امارات", aws("me-central-1", beacon=False)),
    "mumbai": ("Mumbai", "بمبئی", aws("ap-south-1")),
    "singapore": ("Singapore", "سنگاپور", aws("ap-southeast-1")),
    "hongkong": ("Hong Kong", "هنگ‌کنگ", aws("ap-east-1")),
    "tokyo": ("Tokyo", "توکیو", aws("ap-northeast-1")),
    "seoul": ("Seoul", "سئول", aws("ap-northeast-2")),
    "jakarta": ("Jakarta", "جاکارتا", aws("ap-southeast-3")),
    "sydney": ("Sydney", "سیدنی", aws("ap-southeast-2")),
    "virginia": ("Virginia", "ویرجینیا", aws("us-east-1")),
    "ohio": ("Ohio", "اوهایو", aws("us-east-2")),
    "oregon": ("Oregon", "اورگان", aws("us-west-2")),
    "california": ("California", "کالیفرنیا", aws("us-west-1")),
    "chicago": ("Chicago", "شیکاگو", aws_local("chi", "us-east-1")),
    "dallas": ("Dallas", "دالاس", aws_local("dfw", "us-east-1")),
    "saopaulo": ("São Paulo", "سائوپائولو", aws("sa-east-1")),
}

TENCENT = {
    "frankfurt": "eu-frankfurt", "riyadh": "me-saudi-arabia", "singapore": "ap-singapore",
    "hongkong": "ap-hongkong", "tokyo": "ap-tokyo", "seoul": "ap-seoul", "bangkok": "ap-bangkok",
    "jakarta": "ap-jakarta", "california": "na-siliconvalley", "virginia": "na-ashburn",
    "saopaulo": "sa-saopaulo",
}

REGION_NAMES = {
    "middle-east": ("Middle East", "خاورمیانه"),
    "europe": ("Europe", "اروپا"),
    "asia": ("Asia", "آسیا"),
    "south-asia": ("South Asia", "جنوب آسیا"),
    "southeast-asia": ("Southeast Asia", "جنوب شرق آسیا"),
    "krjp": ("Korea & Japan", "کره و ژاپن"),
    "korea": ("Korea", "کره"),
    "taiwan": ("Taiwan", "تایوان"),
    "north-america": ("North America", "آمریکای شمالی"),
    "na-east": ("NA East", "شرق آمریکا"),
    "na-central": ("NA Central", "مرکز آمریکا"),
    "na-west": ("NA West", "غرب آمریکا"),
    "south-america": ("South America", "آمریکای جنوبی"),
    "brazil": ("Brazil", "برزیل"),
    "oceania": ("Oceania", "اقیانوسیه"),
    "global": ("Global", "جهانی"),
    "america": ("America", "آمریکا"),
    "tw-hk-mo": ("TW, HK, MO", "تایوان، هنگ‌کنگ، ماکائو"),
}


def region(rid, *parts, name=None):
    en, fa = name or REGION_NAMES[rid]
    targets = []
    for p in parts:
        targets.extend(p)
    seen, uniq = set(), []
    for t in targets:
        if t["host"] not in seen:
            seen.add(t["host"])
            uniq.append(t)
    return {"id": rid, "name": {"en": en, "fa": fa}, "targets": uniq}


def city(*names):
    out = []
    for n in names:
        out.extend(CITY[n][2])
    return out


def tc(*names):
    out = []
    for n in names:
        out.extend(tencent(TENCENT[n]))
    return out


def per_city(rid_prefix, *names):
    """One region per city (used where players pick a data center)."""
    return [region(f"{rid_prefix}-{n}", CITY[n][2], name=(CITY[n][0], CITY[n][1])) for n in names]


EMULATORS = [  # PUBG Mobile & co. on Windows run inside an Android emulator
    "AndroidEmulatorEn.exe", "AndroidEmulatorEx.exe", "AndroidEmulator.exe", "aow_exe.exe",  # GameLoop
    "HD-Player.exe",  # BlueStacks
    "dnplayer.exe", "Ld9BoxHeadless.exe", "LdVBoxHeadless.exe",  # LDPlayer
    "MEmu.exe", "MEmuHeadless.exe",  # MEmu
    "NoxVMHandle.exe", "Nox.exe",  # Nox
]


def game(gid, en, fa, platforms, regions, android=(), windows=(), dynamic=None):
    g = {"id": gid, "name": {"en": en, "fa": fa}, "platforms": platforms, "icon": gid, "regions": regions}
    procs = {}
    if android:
        procs["android"] = list(android)
    if windows:
        procs["windows"] = list(windows)
    if procs:
        g["processes"] = procs
    if dynamic:
        g["dynamic"] = dynamic
    return g


BOTH = ["android", "windows"]
PC = ["windows"]

GAMES = [
    # ---- mobile (also playable on Windows through an emulator)
    game("pubg-mobile", "PUBG Mobile", "پابجی موبایل", BOTH, [
        region("middle-east", tc("riyadh"), city("bahrain", "uae")),
        region("europe", tc("frankfurt"), city("frankfurt")),
        region("asia", tc("singapore", "hongkong"), city("singapore")),
        region("krjp", tc("seoul", "tokyo"), city("seoul", "tokyo")),
        region("north-america", tc("virginia", "california"), city("virginia")),
        region("south-america", tc("saopaulo"), city("saopaulo")),
    ], android=["com.tencent.ig", "com.pubg.krmobile", "com.vng.pubgmobile", "com.rekoo.pubgm", "com.pubg.imobile"],
        windows=EMULATORS),
    game("cod-mobile", "Call of Duty: Mobile", "کالاف دیوتی موبایل", BOTH, [
        region("middle-east", city("bahrain", "uae"), tc("riyadh")),
        region("europe", city("frankfurt", "london"), tc("frankfurt")),
        region("asia", city("singapore", "hongkong", "mumbai"), tc("singapore")),
        region("north-america", city("virginia", "oregon"), tc("virginia")),
        region("south-america", city("saopaulo")),
    ], android=["com.activision.callofduty.shooter", "com.garena.game.codm", "com.vng.codmvn"], windows=EMULATORS),
    game("free-fire", "Free Fire", "فری فایر", BOTH, [
        region("middle-east", city("bahrain", "uae")),
        region("europe", city("frankfurt")),
        region("southeast-asia", city("singapore"), tc("singapore")),
        region("south-asia", city("mumbai")),
        region("brazil", city("saopaulo")),
        region("north-america", city("virginia")),
    ], android=["com.dts.freefireth", "com.dts.freefiremax"], windows=EMULATORS),
    game("mobile-legends", "Mobile Legends: Bang Bang", "موبایل لجندز", BOTH, [
        region("southeast-asia", city("singapore", "jakarta"), tc("singapore", "jakarta")),
        region("europe", city("frankfurt")),
        region("north-america", city("virginia")),
    ], android=["com.mobile.legends"], windows=EMULATORS),
    game("clash-royale", "Clash Royale", "کلش رویال", BOTH, [
        region("global", ips("game.clashroyaleapp.com", tcp=[9339], note="official")),
    ], android=["com.supercell.clashroyale"], windows=EMULATORS),
    game("clash-of-clans", "Clash of Clans", "کلش آف کلنز", BOTH, [
        region("global", ips("game.clashofclans.com", tcp=[9339], note="official")),
    ], android=["com.supercell.clashofclans"], windows=EMULATORS),
    game("brawl-stars", "Brawl Stars", "براول استارز", BOTH, [
        region("global", ips("game.brawlstarsgame.com", tcp=[9339], note="official")),
    ], android=["com.supercell.brawlstars"], windows=EMULATORS),
    game("fortnite", "Fortnite", "فورتنایت", BOTH, [
        region("middle-east", epic("bah", "mum")),
        region("europe", epic("de", "gb", "fr")),
        region("na-east", epic("va", "oh")),
        region("na-central", epic("ia", "tx", "mx")),
        region("na-west", epic("or", "ncal")),
        region("brazil", epic("sao")),
        region("asia", epic("tok")),
        region("oceania", epic("syd")),
    ], android=["com.epicgames.fortnite"], windows=["FortniteClient-Win64-Shipping.exe"]),
    game("hearthstone", "Hearthstone", "هارتستون", BOTH, [
        region("europe", ips("185.60.112.157", "185.60.112.158", tcp=[1119])),
        region("north-america", ips("24.105.30.129", tcp=[1119]), name=("Americas", "آمریکا")),
        region("asia", ips("110.45.208.1", tcp=[1119]), name=("Korea & Taiwan", "کره و تایوان")),
    ], android=["com.blizzard.wtcg.hearthstone"], windows=["Hearthstone.exe"]),
    game("diablo-immortal", "Diablo Immortal", "دیابلو ایمورتال", BOTH, [
        region("europe", ips("3.70.139.159", "108.128.241.193")),
        region("asia", ips("3.38.60.223")),
        region("north-america", ips("44.231.167.14", "3.136.139.4")),
        region("south-america", ips("54.232.63.226")),
        region("oceania", ips("54.153.186.82")),
    ], android=["com.blizzard.diablo.immortal"], windows=["DiabloImmortal.exe"]),
    game("genshin-impact", "Genshin Impact", "گنشین ایمپکت", BOTH, [
        region("europe", ips("oseurodispatch.yuanshen.com", tcp=[443], note="login")),
        region("asia", ips("osasiadispatch.yuanshen.com", tcp=[443], note="login")),
        region("america", ips("osusadispatch.yuanshen.com", tcp=[443], note="login")),
        region("tw-hk-mo", ips("oschtdispatch.yuanshen.com", tcp=[443], note="login")),
    ], android=["com.miHoYo.GenshinImpact"], windows=["GenshinImpact.exe", "YuanShen.exe"]),

    # ---- PC
    game("valorant", "VALORANT", "ولورانت", PC,
         [region("middle-east", city("bahrain", "uae"))]
         + per_city("eu", "frankfurt", "stockholm", "paris", "london", "spain")
         + per_city("ap", "mumbai", "singapore", "hongkong", "tokyo", "seoul", "sydney")
         + per_city("na", "virginia", "chicago", "dallas", "oregon", "california")
         + [region("brazil", city("saopaulo"))],
         windows=["VALORANT-Win64-Shipping.exe"]),
    game("league-of-legends", "League of Legends", "لیگ آف لجندز", PC, [
        region("middle-east", city("bahrain"), name=("ME1 (Middle East)", "ME1 (خاورمیانه)")),
        region("europe", city("frankfurt", "london"), name=("EUW / EUNE", "EUW / EUNE (اروپا)")),
        region("north-america", city("chicago"), name=("NA", "NA (آمریکای شمالی)")),
        region("brazil", city("saopaulo"), name=("BR", "BR (برزیل)")),
        region("korea", city("seoul"), name=("KR", "KR (کره)")),
        region("krjp", city("tokyo"), name=("JP", "JP (ژاپن)")),
        region("southeast-asia", city("singapore"), name=("SEA", "SEA (جنوب شرق آسیا)")),
        region("oceania", city("sydney"), name=("OCE", "OCE (اقیانوسیه)")),
    ], windows=["League of Legends.exe"]),
    game("cs2", "Counter-Strike 2", "کانتر استرایک ۲", PC, [],
         windows=["cs2.exe"], dynamic={"type": "valve-sdr", "appid": 730}),
    game("dota2", "Dota 2", "دوتا ۲", PC, [],
         windows=["dota2.exe"], dynamic={"type": "valve-sdr", "appid": 570}),
    game("deadlock", "Deadlock", "ددلاک", PC, [],
         windows=["deadlock.exe"], dynamic={"type": "valve-sdr", "appid": 1422450}),
    game("apex-legends", "Apex Legends", "اپکس لجندز", PC, [
        region("middle-east", city("bahrain")),
        region("europe", city("frankfurt", "london")),
        region("asia", city("singapore", "tokyo", "mumbai")),
        region("north-america", city("virginia", "oregon", "dallas")),
        region("south-america", city("saopaulo")),
        region("oceania", city("sydney")),
    ], windows=["r5apex.exe", "r5apex_dx12.exe"]),
    game("pubg-battlegrounds", "PUBG: Battlegrounds", "پابجی (کامپیوتر)", PC, [
        region("europe", city("frankfurt")),
        region("asia", city("seoul", "tokyo"), name=("Asia (KR/JP)", "آسیا (کره و ژاپن)")),
        region("southeast-asia", city("singapore")),
        region("north-america", city("ohio", "virginia")),
        region("south-america", city("saopaulo")),
        region("oceania", city("sydney")),
    ], windows=["TslGame.exe"]),
    game("overwatch-2", "Overwatch 2", "اورواچ ۲", PC, [
        region("middle-east", city("bahrain")),
        region("europe", ips("185.60.114.159", "185.60.112.157", tcp=[1119])),
        region("na-west", ips("24.105.30.129", tcp=[1119])),
        region("na-central", ips("24.105.62.129", tcp=[1119])),
        region("brazil", ips("54.207.107.12")),
        region("korea", ips("211.234.110.1")),
        region("taiwan", ips("5.42.160.129")),
    ], windows=["Overwatch.exe"]),
    game("world-of-warcraft", "World of Warcraft", "ورلد آف وارکرفت", PC, [
        region("europe", ips("185.60.112.157", "185.60.112.158", "185.60.114.159", tcp=[3724, 1119])),
        region("na-west", ips("137.221.105.2", tcp=[3724, 1119])),
        region("na-central", ips("24.105.62.129", tcp=[3724, 1119])),
        region("korea", ips("211.115.104.1", tcp=[3724])),
        region("taiwan", ips("5.42.162.1", tcp=[3724])),
        region("oceania", ips("103.4.115.248", tcp=[3724])),
    ], windows=["Wow.exe", "WowClassic.exe"]),
    game("diablo-iv", "Diablo IV", "دیابلو ۴", PC, [
        region("europe", ips("35.240.124.178")),
        region("asia", ips("34.64.174.8")),
        region("na-central", ips("34.170.230.40")),
        region("na-west", ips("34.105.4.61")),
        region("south-america", ips("35.199.127.159")),
        region("oceania", ips("34.116.85.89")),
    ], windows=["Diablo IV.exe"]),
    game("rocket-league", "Rocket League", "راکت لیگ", PC, [
        region("middle-east", city("bahrain")),
        region("europe", city("frankfurt", "london")),
        region("asia", city("singapore", "tokyo")),
        region("na-east", city("virginia")),
        region("na-west", city("oregon")),
        region("south-america", city("saopaulo")),
        region("oceania", city("sydney")),
    ], windows=["RocketLeague.exe"]),
    game("call-of-duty", "Call of Duty / Warzone", "کالاف دیوتی / وارزون", PC, [
        region("middle-east", city("bahrain", "uae")),
        region("europe", city("frankfurt", "london")),
        region("asia", city("singapore", "tokyo")),
        region("north-america", city("virginia", "oregon", "dallas")),
        region("south-america", city("saopaulo")),
        region("oceania", city("sydney")),
    ], windows=["cod.exe", "cod24-cod.exe", "cod25-cod.exe"]),
    game("rainbow-six-siege", "Rainbow Six Siege", "رینبو سیکس سیج", PC, [
        region("middle-east", city("uae")),
        region("europe", city("ireland", "frankfurt")),
        region("asia", city("singapore", "tokyo")),
        region("north-america", city("virginia", "california")),
        region("south-america", city("saopaulo")),
        region("oceania", city("sydney")),
    ], windows=["RainbowSix.exe", "RainbowSix_Vulkan.exe", "RainbowSix_DX11.exe"]),
    game("minecraft-hypixel", "Minecraft (Hypixel)", "ماینکرفت (هایپیکسل)", PC, [
        region("north-america", ips("mc.hypixel.net", tcp=[25565], note="official")),
    ], windows=["javaw.exe"]),
]


def validate(doc):
    ids = set()
    for g in doc["games"]:
        assert g["id"] not in ids, g["id"]
        ids.add(g["id"])
        assert g["regions"] or g.get("dynamic"), g["id"]
        rids = set()
        for r in g["regions"]:
            assert r["id"] not in rids, (g["id"], r["id"])
            rids.add(r["id"])
            assert r["targets"], (g["id"], r["id"])
            for t in r["targets"]:
                assert t.get("icmp") or t.get("tcpPorts") or t.get("udpEcho"), t
                assert t["note"] in ("official", "approx", "login", "unverified"), t


def games():
    doc = {"version": 1, "updated": UPDATED, "games": GAMES}
    validate(doc)
    json.dump(doc, sys.stdout, ensure_ascii=False, indent=1)
    sys.stdout.write("\n")


def iran(v4file, v6file):
    nets = []
    for path in (v4file, v6file):
        with open(path) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#"):
                    nets.append(ipaddress.ip_network(line, strict=True))
    v4 = list(ipaddress.collapse_addresses(n for n in nets if n.version == 4))
    v6 = list(ipaddress.collapse_addresses(n for n in nets if n.version == 6))
    print("# Iran (IR) IP ranges, IPv4 then IPv6, aggregated")
    print("# Source: https://github.com/ipverse/rir-ip (CC0 1.0), RIR delegation data")
    print(f"# Updated: {UPDATED}; ipv4: {len(v4)}; ipv6: {len(v6)}")
    for n in v4 + v6:
        print(n)


if __name__ == "__main__":
    if sys.argv[1:2] == ["games"]:
        games()
    elif sys.argv[1:2] == ["iran"] and len(sys.argv) == 4:
        iran(sys.argv[2], sys.argv[3])
    else:
        sys.exit(__doc__)
