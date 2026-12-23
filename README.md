# Shot Notes

Check a video shot list before spending credits on a batch of renders. This image runs the [Shot Notes Python estimator](https://pypi.org/project/muse-video-shot-notes/0.1.0/) without requiring a local Python installation. It works on Linux arm64 and amd64.

## Check a CSV over standard input

Save this example as `shots.csv` in UTF-8.

```csv
clip_id,status,aspect_ratio,requested_duration_s
wide,done,16:9,10
hands,planned,16:9,6
portrait,planned,9:16,5
```

Run the estimator with networking disabled and a read-only filesystem.

```sh
docker run --rm -i --network none --read-only musevideotools/shot-notes:0.1.0 < shots.csv
```

The completed opening is skipped. The two planned takes use 11 seconds.

```text
hands  16:9  6s  24 credits
portrait  9:16  5s  20 credits
Planned: 2 | Skipped: 1
Estimated: 11s at 4 credits/s = 44 credits
```

## Check a mounted file

```sh
docker run --rm --network none --read-only -v "$PWD/shots.csv:/data/shots.csv:ro" musevideotools/shot-notes:0.1.0 /data/shots.csv
```

The process runs as UID 65534. If your container cannot read the mounted file, use standard input instead. An invalid shot log exits with code 2. Each clip needs a unique ID. Use whole seconds from 4 to 30 for planned takes. Check skipped rows carefully because only the status planned counts, ignoring case.

Maintained by [Muse Video](https://muse-video.ai/). Version 0.1.0 assumes four credits per requested second for Muse Video 2.0 with sound. Confirm the current price in the generator before placing an order. This command does not submit jobs or send your CSV to a server.

## Rebuild the image

The [source repository](https://github.com/musevideoai/shot-notes-docker) includes the Python module, the stdin adapter and the Dockerfile. From its root, run:

```sh
docker build -t shot-notes-local .
docker run --rm -i --network none --read-only shot-notes-local < shots.csv
```

The pinned base image supplies the Python runtime. The estimator uses only the standard library.
