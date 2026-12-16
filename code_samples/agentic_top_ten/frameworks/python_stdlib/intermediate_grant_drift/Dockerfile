FROM python:3.12-slim
WORKDIR /sample
COPY main.py check.py test_check.py example.csv ./
USER 65532:65532
RUN ["python", "-I", "-B", "test_check.py"]
CMD ["python", "-I", "-B", "main.py"]
