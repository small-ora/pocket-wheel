# P1 与 P2 的文件生成与复查

所有命令在仓库根目录执行。共享尺寸在 [p1.py](p1.py)。使用 KiCad 10.0.8 的 pcbnew Python 绑定、kicad-cli、CadQuery 2.7 和 NumPy。下方的系统 Python 用于 pcbnew，另一个 Python 环境安装了 CadQuery 和 NumPy。脚本输出到本地 build 目录，保留已提交的设计文件。

## 检查实际板文件与模型

```sh
/usr/bin/python3 design/check_board.py
python3 design/case.py
python3 design/mesh_check.py
```

- [check_board.py](check_board.py) 重新加载 KiCad 工程与转盘文件，核对尺寸、规则、孔位、层数和禁布区，并运行两次 DRC，核对预算。当前主板没有网络和布线，进入电气设计后应改用原理图一致性和完整连线检查。
- [case.py](case.py) 以机身左下角为 STEP 基准导出实际板框。从导出的底面保留外轮廓和内孔，按 1.60 mm 名义总厚度拉伸，避免只用 KiCad 裸基材厚度。核对独立参数模型，检查 21 个实体两两干涉、10 个离散装入位姿，重新打开装配 STEP。使用 P0 和 P1 的 STEP 提取对比条。
- [mesh_check.py](mesh_check.py) 直接检查五个输出 STL 的包围盒、非退化三角面、边方向配对、欧拉示性数、连通分量与有向体积。

## 修改板框或更新插图

```sh
/usr/bin/python3 design/board.py
```

[board.py](board.py) 生成一个新的无布线板框到 build 目录，并复制工程规则。仅用于机械草案。先在 KiCad 审核，再决定是否更新 hardware/mainboard 下的主板。重新生成会改变对象 UUID，不可用此脚本覆盖布好线的工程。机身左上角对应 KiCad 坐标 (67.5, 24)，机器底边 y=136。

```sh
blender -b -t 7 -P design/render.py
python3 design/sheet.py
```

[render.py](render.py) 用 Blender 4.3 读取试握件、前框与后盖 STL 生成材质示意。[sheet.py](sheet.py) 通过 ImageMagick 与 Inkscape 输出 SVG 和 PNG，中文字体用 Noto Sans CJK SC。主板分区读取共享参数，截面标注针对 P1，改版后需同步检查图中固定标注。

## P2 轻薄版

默认命令保留 P1 的行为。P2 参数在 [p2.py](p2.py)，通过 [revision.py](revision.py) 选择版本。以下命令在根目录执行，输出到 build/p2。

```sh
/usr/bin/python3 design/board.py --p2
/usr/bin/python3 design/check_board.py --p2
python3 design/case.py --p2
python3 design/mesh_check.py --p2
python3 design/compare.py --built
blender -b -t 7 --python-exit-code 1 -P design/render.py -- --p2
python3 design/plate_p2.py
```

第一个命令只重建机械草图到 build/p2。检查与装配命令始终读取 hardware/mainboard 里已审查的板文件。修改板框时，先对照新旧文件，确认不会丢失电气设计。P2 量规由 KiCad 输出板形重建，核对 4 个安装孔和 1 个圆角开口。装配测试增加显示排线座与绝缘片占位，检查 23 个实体并测试 10 个装入位置。

[质量估算](compare.py)不加参数时直接读取仓库中两版装配 STEP 和预算表。加 --built 时使用本次新生成的 P2 STEP。[P2 总图](plate_p2.py)读取估算表和渲染结果。图中的结构分区表示占用体积，不能用作生产封装。P2 可打印模型只包含 mechanical/P2 下的五个 STL，build/p2 下的 view 文件仅供渲染。
