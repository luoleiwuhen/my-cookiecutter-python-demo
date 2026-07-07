# {{ cookiecutter.project_name }}

{{ cookiecutter.description }}

## 1. 快速开始

### 1.1 安装cookiecutter

```bash
python3 -m pip install cookiecutter
python3 -m cookiecutter --help
```

输出结果示例：

```text
Usage: python -m cookiecutter [OPTIONS] TEMPLATE
```

### 1.2 生成项目

通过本地模板生成项目，在模板目录的同级目录执行：

```bash
python3 -m cookiecutter ./my-cookiecutter-python-demo
```

或者通过github模板生成项目：

```bash
python3 -m cookiecutter https://xxx/cookiecutter-python-demo-template.git --output-dir ./generated-projects
```

> 模板仓库里必须保留 `cookiecutter.json` 在根目录，否则 Cookiecutter 无法识别模板。
> --output-dir: 指定生成项目的目录

输入命令之后，会提示你输入参数，然后按提示输入参数.

### 1.3 运行项目

项目生成之后。

```bash
cd {{ cookiecutter.package_name }}
# 创建虚拟环境
python3 -m venv .venv
source .venv/bin/activate

# 安装依赖
python -m pip install -U pip
python -m pip install -e .

# 运行程序
python -m {{ cookiecutter.package_name }} --help

# 运行测试
python -m pip install pytest
pytest

# 运行单元测试
python -m {{ cookiecutter.package_name }}
```

期望输出示例：

```text
Hello, world!
```

至此项目创建并运行成功。
