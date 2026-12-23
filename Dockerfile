FROM python:3.13-alpine@sha256:2dafa4c95926379dcc636436837cce19e084c7c42cf65f141e011529febca06e
LABEL org.opencontainers.image.title="Muse Video Shot Notes" \
      org.opencontainers.image.description="Check shot logs and estimate planned credits from local CSV input" \
      org.opencontainers.image.url="https://muse-video.ai/" \
      org.opencontainers.image.version="0.1.0"
ARG BUILD_DATE=2026-12-23T02:29:04Z
LABEL org.opencontainers.image.created="$BUILD_DATE" \
      org.opencontainers.image.source="https://github.com/musevideoai/shot-notes-docker" \
      org.opencontainers.image.licenses="MIT" \
      io.artifacthub.package.readme-url="https://raw.githubusercontent.com/musevideoai/shot-notes-docker/main/README.md"
WORKDIR /app
COPY muse_video_shot_notes.py run.py LICENSE ./
USER 65534:65534
ENTRYPOINT ["python", "-B", "/app/run.py"]
