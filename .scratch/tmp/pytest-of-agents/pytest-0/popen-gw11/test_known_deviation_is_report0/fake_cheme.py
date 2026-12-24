
import runpy, sys
assert sys.argv[1] == "run", sys.argv
sys.argv = sys.argv[2:]
runpy.run_path(sys.argv[0], run_name="__main__")
