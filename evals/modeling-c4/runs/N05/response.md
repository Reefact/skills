A **Docker container** is a running, isolated instance of an application packaged with its dependencies and configuration.

Instead of installing the application and all its required libraries directly on a computer, you package them into a **Docker image** and use Docker to run that image as a container.

For example, you could package a .NET API with the .NET runtime and its compiled code, then run it as a container on a development laptop or a server:

```bash
docker run -p 8080:80 my-api
```

The container runs the application in an isolated environment, and Docker maps port 8080 on the host to port 80 inside the container.

The key distinctions:

| Concept | Meaning |
|---|---|
| Docker image | The packaged, reusable application and its dependencies. |
| Docker container | A running (or stopped) instance of an image. You can run several containers from the same image. |
| Virtual machine | A virtual computer with its own operating-system kernel. |

Unlike a typical virtual machine, a container shares the host's Linux kernel (or the kernel of a Linux VM when Docker runs Linux containers on macOS or Windows). This usually makes containers quicker to start and less resource-intensive than VMs.

Containers have isolated processes, filesystem views and networking. They are often disposable: use a volume or external storage for data that must survive container replacement.

In short, Docker helps an application run consistently across development, testing and production without separately installing its runtime dependencies everywhere.
