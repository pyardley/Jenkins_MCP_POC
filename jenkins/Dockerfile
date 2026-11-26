FROM jenkins/jenkins:lts

USER root
ENV PIP_BREAK_SYSTEM_PACKAGES=1
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        python3 \
        python3-pip \
        python3-venv \
        git \
        curl \
        ca-certificates \
    && rm -rf /var/lib/apt/lists/* \
    && python3 -m pip install --no-cache-dir 'pytest==8.3.4'

COPY jenkins/plugins.txt /usr/share/jenkins/ref/plugins.txt
COPY jenkins/init-tokens.groovy /usr/share/jenkins/ref/init.groovy.d/init-tokens.groovy
RUN jenkins-plugin-cli --plugin-file /usr/share/jenkins/ref/plugins.txt

USER jenkins
ENV JAVA_OPTS="-Djenkins.install.runSetupWizard=false" \
    CASC_JENKINS_CONFIG="/var/jenkins_casc/casc.yaml" \
    JENKINS_SLAVE_AGENT_PORT="-1"
