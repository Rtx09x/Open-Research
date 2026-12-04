
from run_tests import main

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O: exact certificate checks use assertions.')
    main()
