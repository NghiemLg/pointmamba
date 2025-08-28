## Thư mục docker

Chứa `Dockerfile` để tái lập môi trường.

Build image:

```bash
docker build -t pointmamba:latest -f docker/Dockerfile .
```

Chạy container với GPU:

```bash
docker run --gpus all -it --rm -v $PWD:/workspace pointmamba:latest bash
```


