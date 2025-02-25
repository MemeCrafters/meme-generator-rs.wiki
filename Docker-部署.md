## 运行

```shell
docker run -d \
  --name=meme-generator \
  -p 2233:2233 \
  --restart always \
  meetwq/meme-generator-rs:main
```

运行后可通过 api 方式调用
