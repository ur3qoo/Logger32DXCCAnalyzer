from models.adif_header import AdifHeader

header = AdifHeader()

header.set("PROGRAMID", "Logger32")

header.set("ADIF_VER", "3.1.5")

print(header.program)

print(header.to_adif())
