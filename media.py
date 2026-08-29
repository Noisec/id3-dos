from mutagen.id3 import ID3, ID3NoHeaderError, TXXX, COMM, TIT2, APIC

FILENAME = "song.mp3"

def make_id3(fname):
    try:
        tags = ID3(fname)
    except ID3NoHeaderError:
        tags = ID3()
        tags.save(fname)
        tags = ID3(fname)
    return tags

tags = make_id3(FILENAME)

from mutagen.id3 import TIT2, TPE1, TALB, TCON, COMM, TXXX

tille ="ال"

coverming = b"\xff\xd8\xff" + b"\x00"
tags.add(APIC(
    encoding=3,
    mime="image/jpeg",
    type=3,
    desc="cover",
    data=coverimg,
))

for i in range(46000):
    tags.add(TXXX(encoding=3, desc=f"{i}", text="a"))


tags.save(FILENAME)
print("Done")