from drive import *
directory=root/'public-tree'
tests=[('unittest',['python3','-m','unittest','discover','-s','tests','-v']),('benchmark',['python3','tests/run_fixture_benchmark.py']),('replay',['python3','examples/independent-review/recheck/replay.py'])]
exits={}
for label,cmd in tests:
    exits[label]=run(label,cmd,cwd=directory)
    print((actual/(label+'.stdout')).read_text()[-900:])
    print((actual/(label+'.stderr')).read_text()[-500:])
write(actual/'gates.json',exits)
sys.exit(int(any(exits.values())))
