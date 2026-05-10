# resource_matcher.py 代码逻辑解释

> 目标读者：对Python高级特性和相关库不熟悉的初学者

---

## 这个文件是干什么的？

简单说：**它是一个"资源查询员"**。

当AI Agent分析完用户的求助信息（比如判断出是"医疗类"、紧急程度"高"），
就会来找这个文件，问它："医疗类有哪些资源？推荐什么行动？"

---

## 整体结构

```
ResourceMatcher 类
├── __init__()          → 初始化，加载资源数据库
├── _load_resources()   → 私有方法，从JSON文件读取资源（或用默认数据）
├── find_resources()    → 查找某类别的"资源"（热线、平台等）
├── find_organizations() → 查找某类别的"组织"（慈善机构等）
└── generate_actions()  → 根据类别+紧急程度，生成建议行动列表
```

---

## 逐段解释

### 第一段：导入库

```python
import json
import os
```

- `json` — Python内置库，用来读取 `.json` 格式的文件
- `os` — Python内置库，用来处理文件路径（找到文件在哪里）

这两个都是Python自带的，不需要额外安装。

---

### 第二段：`__init__` 初始化方法

```python
def __init__(self):
    self.resources = self._load_resources()
```

`__init__` 是类的"构造方法"，每次创建 `ResourceMatcher` 对象时自动执行。

这里只做了一件事：调用 `_load_resources()` 把资源数据加载进来，
存到 `self.resources` 里，之后其他方法都可以用这份数据。

**比喻**：就像餐厅开门前先把菜单印好放在前台，之后服务员随时可以拿来查。

---

### 第三段：`_load_resources` 加载资源数据

```python
def _load_resources(self) -> dict:
    resource_file = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'resources.json')
    if os.path.exists(resource_file):
        with open(resource_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    else:
        return { ...默认数据... }
```

**为什么方法名前有下划线 `_`？**

`_load_resources` 前面的 `_` 是一个约定，意思是"这是内部方法，外部不要直接调用"。
就像餐厅的后厨，客人不需要直接进去，只需要点菜就好。

**`os.path.join(...)` 在做什么？**

它在拼接文件路径，找到 `resources.json` 在哪里。

```
os.path.dirname(__file__)  → 当前文件所在的目录
                              比如：d:\Charity_project\src\resource\

'..', '..'                 → 往上走两层目录
                              第一个'..'：d:\Charity_project\src\
                              第二个'..'：d:\Charity_project\

'data', 'resources.json'   → 再进入data文件夹找文件
                              最终：d:\Charity_project\data\resources.json
```

**`if os.path.exists(...)` 在做什么？**

检查这个文件存不存在：
- 存在 → 读取文件内容
- 不存在 → 用代码里写死的默认数据

这是一种防御性编程，避免文件丢失时程序直接崩溃。

**`with open(...) as f` 在做什么？**

```python
with open(resource_file, 'r', encoding='utf-8') as f:
    return json.load(f)
```

- `open(...)` — 打开文件
- `'r'` — 以"只读"模式打开（read）
- `encoding='utf-8'` — 用UTF-8编码读取，支持中文
- `with ... as f` — 读完后自动关闭文件，不需要手动写 `f.close()`
- `json.load(f)` — 把JSON文件内容转成Python字典

**默认数据长什么样？**

```python
{
    "Education": {
        "resources": ["希望工程", "网易公开课", "掌阅iReader"],
        "organizations": ["中国青少年发展基金会", "字节跳动教育基金会"]
    },
    "Medical": {
        "resources": ["丁香医生", "120急救", "医保查询"],
        "organizations": ["中国红十字会", "阿里健康基金会"]
    },
    ...
}
```

就是一个大字典，key是类别名，value是该类别对应的资源和组织列表。

---

### 第四段：`find_resources` 查找资源

```python
def find_resources(self, category: str) -> list:
    return self.resources.get(category, {}).get("resources", [])
```

**作用**：传入一个类别名，返回该类别的资源列表。

**举例**：
```python
matcher = ResourceMatcher()
matcher.find_resources("Medical")
# 返回：["丁香医生", "120急救", "医保查询"]

matcher.find_resources("不存在的类别")
# 返回：[]  （空列表，不会报错）
```

**`.get(category, {})` 为什么要给默认值 `{}`？**

字典的 `.get(key, 默认值)` 方法：找到key就返回对应值，找不到就返回默认值。

如果直接写 `self.resources[category]`，遇到不存在的类别会报错崩溃。
用 `.get(category, {})` 找不到就返回空字典 `{}`，再接着 `.get("resources", [])` 返回空列表，
程序不会崩溃。

---

### 第五段：`find_organizations` 查找组织

```python
def find_organizations(self, category: str) -> list:
    return self.resources.get(category, {}).get("organizations", [])
```

和 `find_resources` 逻辑完全一样，只是把 `"resources"` 换成了 `"organizations"`。

**举例**：
```python
matcher.find_organizations("Education")
# 返回：["中国青少年发展基金会", "字节跳动教育基金会"]
```

---

### 第六段：`generate_actions` 生成建议行动

```python
def generate_actions(self, category: str, urgency: str) -> list:
    base_actions = {
        "Education": ["联系当地教育局", "申请助学贷款", "寻找兼职机会"],
        "Medical": ["咨询医院社会工作者", "申请医疗救助", "联系保险公司"],
        ...
    }

    actions = base_actions.get(category, ["联系相关政府部门", "寻求专业帮助"])

    if urgency in ["High", "Critical"]:
        actions.insert(0, "立即寻求紧急帮助")

    return actions
```

**作用**：根据类别和紧急程度，返回一个建议行动的列表。

**流程：**

```
第一步：根据 category 从 base_actions 里取出对应的建议列表
        比如 category="Medical" → ["咨询医院社会工作者", "申请医疗救助", "联系保险公司"]

第二步：检查紧急程度
        如果 urgency 是 "High" 或 "Critical"
        → 在列表最前面插入 "立即寻求紧急帮助"

第三步：返回最终列表
```

**`actions.insert(0, "立即寻求紧急帮助")` 是什么意思？**

`insert(位置, 内容)` 在列表的指定位置插入一个元素。
`0` 表示插到最前面（列表下标从0开始）。

**举例**：
```python
# 普通情况（urgency = "Medium"）
generate_actions("Medical", "Medium")
# 返回：["咨询医院社会工作者", "申请医疗救助", "联系保险公司"]

# 紧急情况（urgency = "High"）
generate_actions("Medical", "High")
# 返回：["立即寻求紧急帮助", "咨询医院社会工作者", "申请医疗救助", "联系保险公司"]
#         ↑ 自动插到最前面
```

---

## 整体数据流

```
Agent 分析完用户求助
    ↓
category = "Medical", urgency = "High"
    ↓
ResourceMatcher.find_resources("Medical")
    → ["丁香医生", "120急救", "医保查询"]

ResourceMatcher.find_organizations("Medical")
    → ["中国红十字会", "阿里健康基金会"]

ResourceMatcher.generate_actions("Medical", "High")
    → ["立即寻求紧急帮助", "咨询医院社会工作者", "申请医疗救助", "联系保险公司"]
    ↓
返回给用户
```

---

## 总结

| 方法 | 输入 | 输出 |
|------|------|------|
| `_load_resources()` | 无 | 完整资源字典（从文件或默认数据） |
| `find_resources(category)` | 类别名 | 该类别的资源列表 |
| `find_organizations(category)` | 类别名 | 该类别的组织列表 |
| `generate_actions(category, urgency)` | 类别名 + 紧急程度 | 建议行动列表（紧急时自动加提示） |
