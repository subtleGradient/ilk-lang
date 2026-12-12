"""Instrument G35: terminate at first sonic step, save previous/hit states."""
import contextlib
import io
from pathlib import Path
import runpy

buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    runpy.run_path(str(Path(__file__).with_name("g35_build.py")))
src = buf.getvalue()
mark = "        if (step%(rate/8)"
assert src.count(mark) == 1
print(src.replace(mark, """        if (peak2>=1) {
            FILE *f=fopen(argv[3],"wb");
            if (!f || fwrite(prior,sizeof(Parcel),n*n,f)!=(size_t)n*n ||
                fwrite(a,sizeof(Parcel),n*n,f)!=(size_t)n*n || fclose(f)) return 4;
            break;
        }
""" + mark).replace("argc!=3", "argc!=4"))
