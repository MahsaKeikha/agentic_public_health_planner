from orchestration.orchestrator import run
def test_run(): assert run({'goal':'x'})['system']=='F144'
