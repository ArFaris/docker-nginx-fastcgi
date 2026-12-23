FROM debian:bookworm-slim AS build
RUN apt-get update && apt-get install -y --no-install-recommends gcc libc6-dev \
    && rm -rf /var/lib/apt/lists/*
COPY src/status.c /src/status.c
RUN gcc -std=c11 -O2 -Wall -Wextra -Werror /src/status.c -o /status

FROM debian:bookworm-slim
RUN apt-get update && apt-get install -y --no-install-recommends fcgiwrap spawn-fcgi \
    && rm -rf /var/lib/apt/lists/*
COPY --from=build --chmod=755 /status /srv/status
USER www-data
EXPOSE 9000
ENTRYPOINT ["/usr/bin/spawn-fcgi", "-n", "-a", "0.0.0.0", "-p", "9000", "--", "/usr/sbin/fcgiwrap"]
