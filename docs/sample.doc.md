# Docmark render

## Architecture

An overview of the system.

## system-flow.dot

```dot
digraph "system_flow.dot" {
  rankdir=LR;
  node [style="rounded", shape=box];
  API -> Service -> Queue
  Queue -> Worker -> Store
}
```
