# Memes R Us

This repo provides the starting material for a Memes R Us website, used for various training efforts.

## Development

This repo can be leveraged in one of two ways, either directly using Compose or using the experimental Dev Environments feature in Docker Desktop.

### Compose

If you wish to use Compose, clone the repo locally and run the following command to spin everything up:

```
docker compose up -d
```

This will pull and build the required container images and start the application stack. Once it's all done, you can open the app at [http://localhost:8000](http://localhost:8000).

When you're done, tear everything down by running:

```
docker compose down
```

## The theme

The site is a mashup of **Dune**, the **Boston Celtics**, and **jazz**. Each page load shows one of three random memes, which live (as SVGs) in `app/static/memes/`. To add another, drop a new image in that folder and add an entry to the `MEMES` list in `app/app.py`.
