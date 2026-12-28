import sys,zipfile
src,dst,new=sys.argv[1:]
with zipfile.ZipFile(src) as a, zipfile.ZipFile(dst,"w",zipfile.ZIP_DEFLATED,compresslevel=1) as b:
    for i in a.infolist():
        b.writestr(i, open(new,"rb").read() if i.filename=="bonsai/__init__.py" else a.read(i))
