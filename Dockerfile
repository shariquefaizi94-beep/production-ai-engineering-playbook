FROM eclipse-temurin:21-jdk
# JDK (not JRE): the tests JarProof generates run with the Java source launcher.
RUN apt-get update \
 && apt-get install -y --no-install-recommends python3 python3-venv git \
 && rm -rf /var/lib/apt/lists/*
COPY . /playbook
WORKDIR /playbook
RUN useradd --create-home app && chown -R app /playbook
USER app
# Runs every offline check: the policy lab, the Python test suite and the Java gateway.
# docker run --rm ghcr.io/shariquefaizi94-beep/production-ai-engineering-playbook
CMD ["sh", "-c", "python3 engine.py && python3 -m unittest && java java_ai/PolicyGateway.java"]
