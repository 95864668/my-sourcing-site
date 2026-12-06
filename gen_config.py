#!/usr/bin/env python3
# 根据 content/site.json 自动生成 Decap CMS (Netlify CMS) 的 config.yml
import json, os

base = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(base, 'content', 'site.json'), encoding='utf-8'))

# 中文标签映射（后台里显示得更友好）
labels = {
 'shared': '联系方式与品牌（双语共用）',
 'brand_top': '品牌主名（如 Luxe）', 'brand_sub': '品牌副标题（如 Sourcing Agent）',
 'email': '联系邮箱', 'phone': 'WhatsApp / 微信 / 电话',
 'nav_services': '导航-服务', 'nav_process': '导航-采购之旅', 'nav_reviews': '导航-评价',
 'nav_gallery': '导航-图库', 'nav_contact': '导航-联系', 'nav_cta': '导航-报价按钮',
 'hero_tag': '首页-顶部小标签', 'hero_title_a': '首页-标题前段', 'hero_title_b': '首页-标题金色中段',
 'hero_title_c': '首页-标题后段', 'hero_desc': '首页-介绍段落', 'hero_cta': '首页-主按钮', 'hero_note': '首页-按钮旁小字',
 'services_kicker': '服务-小标题', 'services_title': '服务-大标题',
 's1_title': '服务1-标题', 's1_desc': '服务1-描述', 's2_title': '服务2-标题', 's2_desc': '服务2-描述',
 's3_title': '服务3-标题', 's3_desc': '服务3-描述', 'learn_more': '服务-了解更多',
 'process_kicker': '流程-小标题', 'process_title': '流程-大标题', 'step': '流程-步骤字样',
 'step1_title': '步骤1-标题', 'step1_cost': '步骤1-价格', 'book_now': '步骤1-预约按钮',
 'included': '通用-费用包含', 'what_we_do': '通用-我们做什么',
 'step1_inc': '步骤1-包含内容', 'step1_do': '步骤1-服务内容',
 'step2_title': '步骤2-标题', 'during_tour': '通用-考察期间', 'after_tour': '通用-考察结束后',
 'step2_a': '步骤2-考察期间内容', 'step2_b': '步骤2-考察后内容',
 'step3_title': '步骤3-标题', 'step3_fee': '步骤3-服务费', 'step3_inc': '步骤3-包含内容',
 'shipping_cost': '通用-运费', 'step3_ship': '步骤3-运费说明',
 'reviews_kicker': '评价-小标题', 'reviews_title': '评价-大标题', 'reviews_sub': '评价-副标题说明',
 'r1_text': '评价1-内容', 'r1_name': '评价1-姓名', 'r1_from': '评价1-身份地区',
 'r2_text': '评价2-内容', 'r2_name': '评价2-姓名', 'r2_from': '评价2-身份地区',
 'r3_text': '评价3-内容', 'r3_name': '评价3-姓名', 'r3_from': '评价3-身份地区',
 'r4_text': '评价4-内容', 'r4_name': '评价4-姓名', 'r4_from': '评价4-身份地区',
 'stat1': '数据1-说明', 'stat2': '数据2-说明', 'stat3': '数据3-说明', 'stat4': '数据4-说明',
 'gallery_kicker': '图库-小标题', 'gallery_title': '图库-大标题',
 'cta_title': '底部-大标题', 'cta_desc': '底部-说明',
 'c_email': '底部-邮箱字样', 'c_wa': '底部-电话字样', 'c_addr': '底部-地址字样', 'c_addr_v': '底部-地址内容',
 'f_name': '表单-姓名', 'f_email': '表单-邮箱', 'f_msg': '表单-需求', 'f_submit': '表单-提交按钮',
 'f_name_ph': '表单-姓名占位提示', 'f_msg_ph': '表单-需求占位提示', 'f_note': '表单-底部小字',
 'rights': '页脚-版权字样',
}
long_keys = {'hero_desc','s1_desc','s2_desc','s3_desc','step1_do','step1_inc','step2_a','step2_b',
             'step3_inc','step3_ship','r1_text','r2_text','r3_text','r4_text','cta_desc','f_msg_ph'}

def yq(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'

def fields_block(obj, indent):
    lines = []
    for k in obj.keys():
        widget = 'text' if k in long_keys else 'string'
        label = labels.get(k, k)
        lines.append(f'{indent}- name: {k}')
        lines.append(f'{indent}  label: {yq(label)}')
        lines.append(f'{indent}  widget: {widget}')
    return '\n'.join(lines)

cfg = []
cfg.append('backend:')
cfg.append('  name: git-gateway')
cfg.append('  branch: main')
cfg.append('')
cfg.append('media_folder: images')
cfg.append('public_folder: /images')
cfg.append('')
cfg.append('collections:')
cfg.append('  - name: site')
cfg.append('    label: "网站内容"')
cfg.append('    files:')
cfg.append('      - name: content')
cfg.append('        label: "双语文案与联系方式"')
cfg.append('        file: content/site.json')
cfg.append('        fields:')
cfg.append('          - name: shared')
cfg.append('            label: ' + yq(labels['shared']))
cfg.append('            widget: object')
cfg.append('            fields:')
cfg.append(fields_block(data['shared'], '              '))
cfg.append('          - name: en')
cfg.append('            label: "English 英文文案"')
cfg.append('            widget: object')
cfg.append('            collapsed: true')
cfg.append('            fields:')
cfg.append(fields_block(data['en'], '              '))
cfg.append('          - name: zh')
cfg.append('            label: "中文文案"')
cfg.append('            widget: object')
cfg.append('            collapsed: true')
cfg.append('            fields:')
cfg.append(fields_block(data['zh'], '              '))

open(os.path.join(base, 'admin', 'config.yml'), 'w', encoding='utf-8').write('\n'.join(cfg) + '\n')
print('config.yml written,', len(data['en']), 'EN fields,', len(data['zh']), 'ZH fields')