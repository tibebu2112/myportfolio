from pathlib import Path
import base64
import shutil

src = Path(__file__).parent / "assets" / "profile.jpg"
b64 = base64.b64encode(src.read_bytes()).decode("ascii")
(Path(__file__).parent / "profile_data.py").write_text(
    f'PROFILE_JPEG_B64 = "{b64}"\n',
    encoding="ascii",
)
shutil.copyfile(src, Path(__file__).parent / "profile.jpg")
print(len(b64))
