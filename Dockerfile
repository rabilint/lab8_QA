FROM jenkins/jenkins:lts
USER root
RUN apt-get update && apt-get install -y python3 python3-pip python3-venv chromium chromium-driver \
    && rm -rf /var/lib/apt/lists/*
RUN curl -o allure.tgz -Ls https://github.com/allure-framework/allure2/releases/download/2.46.2/allure-2.46.2.tgz \
    && tar -zxvf allure.tgz -C /opt/ \
    && rm allure.tgz \
    && ln -s /opt/allure-2.46.2/bin/allure /usr/local/bin/allure
USER jenkins
