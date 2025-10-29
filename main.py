# -*- coding: utf-8 -*-
"""嵌岩桩单桩竖向承载力计算程序入口"""
import sys
from gui import PileGUI

def main():
    """主函数"""
    try:
        app = PileGUI()
        app.mainloop()
    except Exception as e:
        print(f"程序运行出错: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()