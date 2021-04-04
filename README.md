# CloudSyncer

CloudSyncer is a small command line helper for keeping a few local folders in sync.

It is aimed at simple personal setups where you want a quick way to:

- define folder pairs you care about
- describe which files to keep or ignore
- preview what would change before touching anything

The tool does not try to be clever or automatic. It just reads a small config file and prints a plan for what would happen during a sync.

## Status

Work in progress. This is a side project built in spare time, so changes come in small bursts whenever there is a free evening.

## Quick idea

The eventual goal is:

- a `cloudsyncer.yml` config file describing sync profiles
- a `cloudsyncer` CLI with `plan` and `apply` commands
- a simple dry-run mode that only prints what would be copied or removed

## Rough usage sketch

Once everything settles a bit, the day to day usage should look roughly like this:

```bash
cloudsyncer plan --config cloudsyncer.yml
```

Nothing is modified on disk. The command only prints which folders and patterns are part of each profile so that it is easy to double-check the setup.

