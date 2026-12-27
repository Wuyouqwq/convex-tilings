"""Run all finite checks for the acute case without external input."""
if not __debug__:raise ValueError("Keep assertions enabled")
import acute_base,acute_first,acute_pairs,acute_paths

def verify():
    acute_base.highcheck()
    acute_base.rtest()
    acute_first.verify()
    acute_pairs.verify()
    acute_paths.verify()

if __name__=='__main__':
    verify()
    print('acute OK')
