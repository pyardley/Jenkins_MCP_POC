"""Path allow-list checks. No Jenkins connection."""

from jenkins_client import JenkinsClientError, assert_allowed_path


def refuses(path):
    try:
        assert_allowed_path(path)
    except JenkinsClientError:
        return
    raise SystemExit("allowed " + path)


def allows(path):
    assert_allowed_path(path)


allows("/job/sample-app/api/json")
allows("/job/sample-app/4/api/json")
allows("/job/sample-app/4/testReport/api/json")
allows("/job/sample-app/4/consoleText")
allows("/job/sample-app/4/artifact/build-summary.txt")

refuses("/script")
refuses("/credentials/store/system/domain/_/api/json")
refuses("/job/other/api/json")
refuses("/job/sample-app/build")
refuses("/job/sample-app/4/build")
refuses("/job/sample-app/../credentials")
refuses("job/sample-app/api/json")

print("path checks passed")
