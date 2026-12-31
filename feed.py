"""Build the Dalamud entry from a published stable release, never from a draft."""
import datetime, hashlib, json, pathlib, re, sys, zipfile

def update(release, archive, current):
    tag = release["tagName"]
    if release["isDraft"] or release["isPrerelease"] or not re.fullmatch(r"NoMoreLala-v\d+(?:\.\d+){3}",tag):
        raise ValueError("Expected a stable NoMoreLala release")
    url = "https://github.com/teknohe/Mizfitts-Plugins/releases/download/" + tag + "/NoMoreLala.zip"
    asset, = [a for a in release["assets"] if a["name"] == "NoMoreLala.zip"]
    if asset["url"] != url or archive.stat().st_size > 10_000_000:
        raise ValueError("Unexpected release asset")
    digest = "sha256:" + hashlib.sha256(archive.read_bytes()).hexdigest()
    if asset.get("digest") and asset["digest"] != digest:
        raise ValueError("Digest mismatch")
    with zipfile.ZipFile(archive) as z:
        if sorted(z.namelist()) != ["NoMoreLala.dll","NoMoreLala.json"] or sum(x.file_size for x in z.infolist()) > 20_000_000:
            raise ValueError("Expected only the DLL and manifest")
        if not z.read("NoMoreLala.dll").startswith(b"MZ"):
            raise ValueError("Invalid DLL")
        entry = json.loads(z.read("NoMoreLala.json").decode("utf-8-sig"))
    version = entry["AssemblyVersion"]
    if tag != "NoMoreLala-v"+version or entry["InternalName"] != "NoMoreLala" or entry["Name"]!="No More Lala" or not isinstance(entry["DalamudApiLevel"],int):
        raise ValueError("Manifest mismatch")
    def number(v):
        return tuple(map(int,v.split(".")))
    others = []
    for old in current:
        if old["InternalName"] != entry["InternalName"]:
            others.append(old)
        elif number(old["AssemblyVersion"]) >= number(version):
            return current
    stamp = int(datetime.datetime.fromisoformat(release["publishedAt"].replace("Z","+00:00")).timestamp())
    entry.update(DownloadLinkInstall=url,DownloadLinkUpdate=url,LastUpdate=stamp,IsHide=False,IsTestingExclusive=False)
    return others+[entry]

if __name__ == "__main__":
    path = pathlib.Path("repo.json")
    entries = update(json.loads(pathlib.Path(sys.argv[1]).read_text()),pathlib.Path(sys.argv[2]),json.loads(path.read_text()))
    path.write_text(json.dumps(entries,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
