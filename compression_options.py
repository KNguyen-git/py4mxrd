import bitshuffle.h5


#Global compression settings

block_size = 0 #bitshuttle decides on value 
compression_options = {
'compression':bitshuffle.h5.H5FILTER,
'compression_opts':(block_size,bitshuffle.h5.H5_COMPRESS_LZ4),
'dtype':'float64'
}