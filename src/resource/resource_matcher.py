import json
import os

class ResourceMatcher:
    def __init__(self):
        self.resources = self._load_resources()

    def _load_resources(self) -> dict:
        """加载资源数据库"""
        resource_file = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'resources.json')
        if os.path.exists(resource_file):
            with open(resource_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        else:
            # 默认资源数据
            return {
                "Education": {
                    "resources": ["希望工程", "网易公开课", "掌阅iReader"],
                    "organizations": ["中国青少年发展基金会", "字节跳动教育基金会"]
                },
                "Medical": {
                    "resources": ["丁香医生", "120急救", "医保查询"],
                    "organizations": ["中国红十字会", "阿里健康基金会"]
                },
                "Financial": {
                    "resources": ["民政救助热线", "社区帮扶中心"],
                    "organizations": ["中华慈善总会", "地方民政局"]
                },
                "Housing": {
                    "resources": ["住房保障热线", "廉租房申请"],
                    "organizations": ["住房和城乡建设部", "当地房管局"]
                },
                "Legal": {
                    "resources": ["法律援助热线", "12348法律服务"],
                    "organizations": ["司法部法律援助中心", "地方律协"]
                },
                "MentalHealth": {
                    "resources": ["心理援助热线", "心理咨询平台"],
                    "organizations": ["中国心理卫生协会", "蓝丝带心理危机干预中心"]
                },
                "Emergency": {
                    "resources": ["119消防", "110报警", "120急救"],
                    "organizations": ["应急管理部", "中国红十字会"]
                },
                "Other": {
                    "resources": ["社区服务中心", "志愿者平台"],
                    "organizations": ["中华慈善总会", "地方志愿者协会"]
                }
            }

    def find_resources(self, category: str) -> list:
        """查找特定类别的资源"""
        return self.resources.get(category, {}).get("resources", [])

    def find_organizations(self, category: str) -> list:
        """查找特定类别的组织"""
        return self.resources.get(category, {}).get("organizations", [])

    def generate_actions(self, category: str, urgency: str) -> list:
        """根据分类和紧急程度生成建议行动"""
        base_actions = {
            "Education": ["联系当地教育局", "申请助学贷款", "寻找兼职机会"],
            "Medical": ["咨询医院社会工作者", "申请医疗救助", "联系保险公司"],
            "Financial": ["申请最低生活保障", "联系社区帮扶", "寻找公益基金"],
            "Housing": ["申请廉租房", "联系房管部门", "寻求临时安置"],
            "Legal": ["联系法律援助中心", "咨询律师", "收集相关证据"],
            "MentalHealth": ["拨打心理热线", "寻求专业咨询", "加入支持小组"],
            "Emergency": ["立即拨打紧急电话", "联系当地应急部门", "寻求紧急庇护"],
            "Other": ["联系社区服务中心", "咨询相关政府部门", "寻求志愿者帮助"]
        }

        actions = base_actions.get(category, ["联系相关政府部门", "寻求专业帮助"])

        if urgency in ["High", "Critical"]:
            actions.insert(0, "立即寻求紧急帮助")

        return actions