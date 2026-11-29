#config = 'release'
#arch = 'i686'
imageType = 'disk'
imageFS = 'fat32'
imageSize = '250m'
toolchain = '../.toolchains'

# How files are copied into the disk image:
# mountless - creates the file system with the files in it, no mounting (mtools for FAT, mkfs.ext2 -d for ext2)
# guestfs - mounts the image with libguestfs (guestmount), doesn't require admin rights
# mount - mounts the image with losetup + mount, requires sudo
mountMethod = 'mountless'