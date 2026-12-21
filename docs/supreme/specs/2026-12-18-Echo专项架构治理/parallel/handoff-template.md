# 工作卡交接模板

复制下面的结构到对应卡的交接目录。实际目录位于主根 .echo-semantic/local/architecture-work/<卡号>/<批次>/，不写进规划包正文。

```json
{
  "card": "03a",
  "instance": "待填写真实实例",
  "startedAt": "YYYY-MM-DDThh:mm:ssZ",
  "endedAt": null,
  "heads": {
    ".": "sha",
    "echo-agent": "sha",
    "echo-agent-cli": "sha"
  },
  "writePaths": [],
  "readPaths": [],
  "contracts": ["C03"],
  "tests": ["V05"],
  "evidenceDirectory": ".echo-semantic/local/architecture-work/03a/batch-01",
  "implementation": [],
  "handoffRequests": [],
  "commands": [],
  "exits": [],
  "knownFailures": [],
  "readersZero": false,
  "cleanedOwnTarget": false,
  "status": "planned"
}
```

writePaths 必须是 ownership.md 中该组允许的精确路径。readPaths 是实际冻结输入，不能用整个仓库代替。status 只有协调者在看到真实出口、源码和交接后才能改成 accepted。
