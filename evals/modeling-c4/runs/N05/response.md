A **Docker container** is an isolated environment in which an application runs, along with the files, libraries and configuration it needs.

The important distinction is between an **image** and a **container**:

- An image is the packaged template for an application.
- A container is an instance created from that image. You can start, stop and remove it, or run several independently from the same image.

Unlike a typical virtual machine, a Linux container doesn't boot its own full operating system. It shares the host's Linux kernel while isolating its processes, filesystem and network using operating-system mechanisms. On Docker Desktop for Windows or macOS, Linux containers normally use a Linux virtual machine behind the scenes.

For example:

```bash
docker run --name web -d -p 8080:80 nginx
```

Docker pulls the Nginx image if needed, creates a container named `web`, starts it in the background and maps port 8080 on the host to port 80 in the container. You can visit it at `http://localhost:8080`.

Each container has a writable layer that survives stopping and restarting that same container, but is ordinarily lost if the container is removed. Use Docker volumes or bind mounts for data that must outlive the container.

Containers make application environments more reproducible across machines, with less overhead than running a full VM for every application.
