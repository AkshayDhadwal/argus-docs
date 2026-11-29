# A small "customer server" for the walkthrough videos: real services for the agent to discover.
FROM ubuntu:24.04
ARG ROLE=web
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
      nginx redis-server ca-certificates curl procps $( [ "$ROLE" = db ] && echo postgresql ) && rm -rf /var/lib/apt/lists/*
COPY entry.sh /entry.sh
RUN chmod +x /entry.sh
ENTRYPOINT ["/entry.sh"]
