job "hello-devops" {
  datacenters = ["dc1"]
  type        = "service"

  group "app" {
    count = 1

    restart {
      attempts = 2
      interval = "30s"
      delay    = "10s"
      mode     = "fail"
    }

    task "hello-python" {
      driver = "docker"

      config {
        image = "hello-devops:latest"
        # Or from Docker Hub / Registry:
        # image = "username/hello-devops:latest"
      }

      resources {
        cpu    = 100 # 100 MHz minimal CPU allocation
        memory = 128 # 128 MB minimal Memory allocation
      }

      logs {
        max_files     = 3
        max_file_size = 5
      }
    }
  }
}
