from math import ceil
import pandas as pd

'''这里是基础数据创建'''
def create_attribute_dataframe():
    #创建元素克制表
    """前为防守，后为攻击，攻击方克制防守方记为正，例：木——火=2"""
    element =  {
        '冰': [0, 2, -2, -1,-1, 2, -1, -1, -1, 2, -1],
        '火': [-2, 0, 2, 2, 2,-1, 2, 1, -1, -1, 2],
        '木': [2, -2, 0, -2, -2,-2, -2, -1, 2, -1, -1],
        '驴': [1, -1, 2, 0, 0,-2, 2, -1, 2, -1, -1],
        '高驴':[1, -1, 2, 0,0, -2, 2, -1, 2, -1, -1],
        '超火': [-2, 1, 2, 2, 2,0, -1, 2, -1, -1, 2],
        '风': [1, -2, 2, -1, -1,1, 0, -1, -1, -1, -1],
        '花': [1, -1, 1, 1, 1,-2, 1, 0, 2, -1, -1],
        '毒': [1, 1, -2, -2, -2,1, 1, -2, 0, 1, -1],
        '龙': [-2, 1, 1, 1,1, 1, 1, 1, -1, 0, -1],
        '虎': [1, -2, 1, 1, 1,-2, 1, 1, 1, 1, 0]
    }

    attribute_dataframe = pd.DataFrame(element)
    attribute_dataframe.index = ['冰', '火', '木', '驴', '高驴','超火', '风', '花', '毒', '龙', '虎', ]
    return attribute_dataframe

def create_characters() :
    #生成游戏本体
    # 这里是普通人物生成区域
    attribute_list = ['冰', '火', '木', '驴', '超火', '风', '花', '毒', '龙', '虎']
    l_characters= {}
    character1_list = ['超逼', '胡烧', '吊吊', '驴驴', '尖逼', '刮风', '开花', '占位1', '占位2', '占位3']
    character2_list = ['风雪', '嘎水', '森林', '急驴', '月神', '飓风', '金开', '摸摸', '占位4', '歹虎']
    character3_list = ['冰山', '力莲', '大森', '七彩驴', '机械神', '两盾', '花仙', '金刚', '彪龙', '猛虎']
    character4_list = ['风雨雷电', '雷暴', '黄金吊吊', '八卦驴', '黄金尖逼', '黄金揉风', '花王', '毒王', '大火龙', '']
    character_groups = [character1_list, character2_list, character3_list, character4_list]
    for character_number, character_list in zip(range(1, 5), character_groups):
        for character, attribute in zip(character_list, attribute_list):
            l_characters[character] = {'cash': character_number, 'attack': character_number,
                        'defence': character_number + 1,'skill_point': 2 ** (character_number + 1),
                        'grade': character_number,'attribute': attribute }
            if character_number == 1:
                l_characters[character]['skill_point'] = 2
        if character_number == 1:
            del l_characters['占位1'], l_characters['占位2'], l_characters['占位3']
        elif character_number == 2:
            del l_characters['占位4']
        else:
            pass

    # 这里是特殊人物生成区域
    #1驴系本体修改
    l_characters['驴驴']['skill_point']=3
    l_characters['急驴']['skill_point']=12
    #2高驴本体修改
    l_characters['七彩驴']['skill_point']=100
    l_characters['七彩驴']['attribute']='高驴'
    l_characters['八卦驴']['skill_point'] = 200
    l_characters['八卦驴']['attribute'] = '高驴'
    #3风系本体修改
    l_characters['刮风']['skill_point'] = 3
    l_characters['飓风']['skill_point'] = 12
    l_characters['两盾']['skill_point'] = 24
    l_characters['黄金揉风']['skill_point'] = 48
    #4无伤本体修改
    l_characters['风雪']['attack']=0
    return l_characters

def create_skills() :
    #需要添加
    # 这里是普通技能生成区域
    attribute_list = ['冰', '火', '木', '驴', '超火', '风', '花', '毒', '龙', '虎']
    l_defences=['小防','小防','中防','大防','一气万能挡','二气万能挡',]
    l_skills= {}
    skill1_list = ['小破', '小霆', '小砸', '一星', '小杀', '一批', '小单拍', '占位1', '占位2', '占位3', ]
    skill2_list = ['破空', '雷霆', '绝砸', '三星', '惊涛', '三批', '大单拍', '开山', '泡泡', '戒齿', ]
    skill3_list = ['淬砍', '二莲', '死砸', '六星', '鬼影', '六批', '双拍', '一炸', '莲荡', '暴挖', ]
    skill4_list = ['寒流', '四莲', '森罗万象', '十二星', '鬼哭', '千刀', '四拍', '三炸', '龙王异次元',
                   '下山', ]
    skill5_list = ['双寒', '八莲', '双重森罗万象', '小驴(占位100）', '双鬼', '双刀', '八拍', '六炸',
                   '双重龙王异次元', '双重下山']
    skill6_list = ['四寒', '红月', '四重森罗万象', '小驴（占位200）', '四鬼', '四刀', '十六拍', '十二炸', '占位4',
                   '四重下山', ]
    skill_group = [skill1_list, skill2_list, skill3_list, skill4_list, skill5_list, skill6_list]

    for skill_number, skill_list ,l_defence in zip(range(1, 7), skill_group,l_defences):
        for skill, attribute, in zip(skill_list, attribute_list):
            # 攻击，防御，技能点消耗，级别,属性
            l_skills[skill] = {'attack': skill_number - 1, 'defence': skill_number,
                             'skill_point': 2 ** (skill_number - 1), 'grade': skill_number,
                             'attribute': attribute,'respective_defence':l_defence}
            if skill_number == 1:
                l_skills[skill]['attack'] = 1
        if skill_number == 1:
            del l_skills['占位1'], l_skills['占位2'], l_skills['占位3']
        elif skill_number == 6:
            del l_skills['占位4']
        else:
            pass
    # 这里是特殊技能生成区域
    #1驴系技能修改:
    l_skills['一星']['skill_point']=1
    l_skills['三星']['skill_point']=3
    l_skills['六星']['skill_point'] = 6
    l_skills['十二星']['skill_point'] = 12
    l_skills['二星'] = {'attack': 1, 'defence': 1, 'skill_point': 2, 'grade': 1.5,
                        'attribute': '驴', 'respective_defence': '小防'}
    #2风系列技能修改：
    l_skills['一批']['skill_point']=1
    l_skills['三批']['skill_point']=3
    l_skills['六批']['skill_point'] = 6
    l_skills['千刀']['skill_point'] = 12
    l_skills['双刀']['skill_point'] = 24
    l_skills['四刀']['skill_point'] = 48
    l_skills['二批']={'attack': 1, 'defence': 1,'skill_point': 2, 'grade': 1.5,
                             'attribute': '风','respective_defence':'小防'}
    #3高驴系列技能生成
    for i in range(1,21):
        a=str(f'{i}轰')
        l_skills[a] = {'attack': 1, 'defence': 2,'skill_point':i , 'grade': round(1+(i/20),3),
                           'attribute': '高驴', 'respective_defence': '小防'}
    for i in range(21,41):
        a=str(f'{i}轰')
        l_skills[a] = {'attack': 2, 'defence': 3,'skill_point':i , 'grade': round(2+((i-20)/20),3),
                           'attribute': '高驴', 'respective_defence': '中防'}
    for i in range(41,61):
        a=str(f'{i}轰')
        l_skills[a] = {'attack': 3, 'defence': 4,'skill_point':i , 'grade': round(3+((i-40)/40),3),
                           'attribute': '高驴', 'respective_defence': '大防'}
    for i in range(61,81):
        a=str(f'{i}轰')
        l_skills[a] = {'attack': 3, 'defence': 4,'skill_point':i , 'grade': round(3+((i-40)/40),3),
                           'attribute': '高驴', 'respective_defence': '一气万能挡'}
    for i in range(81,101):
        a=str(f'{i}轰')
        l_skills[a] = {'attack': 4, 'defence': 5,'skill_point':i , 'grade': round(4+((i-80)/20),3),
                           'attribute': '高驴', 'respective_defence': '二气万能挡'}
    for i in range(101, 201):
        a = str(f'{i}轰')
        l_skills[a] = {'attack': 5, 'defence': 6, 'skill_point': i, 'grade': round(5 + ((i - 100) / 100), 3),
                       'attribute': '高驴', 'respective_defence': '三气万能挡'}
    #4花系技能修改
    l_skills['大单拍']['respective_defence']='中防'
    return l_skills

def create_players(shield:int,name_list:list) :
    #这里是玩家数据录入区域
    l_players_shield_list = []
    l_players={}
    for player_name in name_list:
        l_players[player_name]={'cash':0, 'shield':6, 'player_skill':{}}
        l_players_shield_list.append(shield)
    return l_players_shield_list,l_players,

def create_defences():
    #这里是防御生成区域
    l_defences={}
    defences_name1=['小防','中防','大防']
    for n,i in enumerate(defences_name1,start=1):
        l_defences[i]={'cash':0,'defence':0}
    defences_name2=['一气万能挡','二气万能挡','三气万能挡']
    for n,i in enumerate(defences_name2,start=1):
        l_defences[i]={'cash':n,'defence':n+2}
    return l_defences

def create_shield_defences():
    #重仔暂时不需要
    print('a')

'''这里是运行逻辑函数'''
def player_card(l_player_number):
    #录入玩家出招
    l_card_list = []
    for i in range(1, l_player_number + 1):
        a = input(f'请player{i}输入')
        l_card_list.append(a)
    return l_card_list

def check_card(l_card_list,l_players):
    #检查有无憋死问题，并增加技能点
    """技能点逻辑：,只增加不扣除"""
    card_judge_list=[]
    false_name_list=[]

    def check_skill():
        #检查技能是否可使用
        try:
            test2 = players[player_name]['player_skill'][skills[card]['attribute']]
        except KeyError:
            print('ERROR')
            card_judge_list.append(False)
            false_name_list.append(player_name)
        timely_skill_point = players[player_name]['player_skill'][skills[card]['attribute']]
        if skills[card]['skill_point'] <= max(timely_skill_point):  # 技能点检验
            card_judge_list.append(True)
        elif skills[card]['skill_point'] > max(timely_skill_point):  # 憋死
            card_judge_list.append(False)
            false_name_list.append(player_name)

    def check_character():
        #检查人物
        if characters[card]['cash'] <= players[player_name]['cash']:
            try:
                test1 = players[player_name]['player_skill'][characters[card]['attribute']]
            except KeyError:
                players[player_name]['player_skill'][characters[card]['attribute']] = []
            players[player_name]['player_skill'][characters[card]['attribute']].append(
                characters[card]['skill_point'])  # 加技能点
            players[player_name]['cash'] -= characters[card]['cash']  # 减气
            players[player_name]['player_skill'][characters[card]['attribute']] = (
                sorted(players[player_name]['player_skill'][characters[card]['attribute']], reverse=True))
            card_judge_list.append(True)
        elif characters[card]['cash'] > players[player_name]['cash']:
            print('ERROR')
            card_judge_list.append(False)
            false_name_list.append(player_name)

    def check_defence():
        #检查防御
        if defences[card]['cash'] <= players[player_name]['cash']:
            players[player_name]['cash'] -= defences[card]['cash']
            card_judge_list.append(True)
        else:
            print('ERROR')
            card_judge_list.append(False)
            false_name_list.append(player_name)

    for player_name, card in zip(l_players.keys(),l_card_list):
        if card in skills.keys():
            check_skill()
        elif card in characters.keys():
            check_character()
        elif card in defences:  # 注意破盾万能与普通万能
            check_defence()
        elif card == 'cash':
            players[player_name]['cash'] += 1
            card_judge_list.append(True)
        else:
            print('ERROR')
            card_judge_list.append(False)
            false_name_list.append(player_name)

    return card_judge_list,false_name_list

def judge_attack(defence_side,attack_side):
    # 下面是判定逻辑函数
    if defence_side in skills.keys() and attack_side in skills.keys():
        if skills[attack_side]['grade']-skills[defence_side]['grade']>=2:#等压
            return True
        elif skills[attack_side]['grade']-skills[defence_side]['grade']<=-2:#等压
            return False
        elif element_dataframe.at[skills[defence_side]['attribute'],skills[attack_side]['attribute']]>0:
            #属性克制
            return True
        elif element_dataframe.at[skills[defence_side]['attribute'],skills[attack_side]['attribute']]==0:
            #同级判定
            if skills[attack_side]['grade']>skills[defence_side]['grade']:
                return True
            else:
                return False
        else:
            return False
    elif defence_side in characters.keys() and attack_side in skills.keys():
        return True
    elif defence_side in characters.keys() and attack_side in characters.keys():
        if element_dataframe.at[characters[defence_side]['attribute'],characters[attack_side]['attribute']]>0:
            return True
        elif element_dataframe.at[characters[defence_side]['attribute'],characters[attack_side]['attribute']]==0:
            if characters[defence_side]['grade']<characters[attack_side]['grade']:
                return True
            else:
                return False
        else:
            return False
    elif defence_side in defences or defence_side=='cash':
        #or defense_side in special_defenses:
        if attack_side in characters.keys() or attack_side in skills.keys():
            return True
        else:
            return False
    else:
        return False

def calculate_attack(defence_side,attack_side,defence_player):
    #下面是计算攻击函数
    lost_cash=False
    deduct_shield=0
    lost_skill_point=0
    def skill_skill():
        element_add_attack = int(element_dataframe.at[
                                     skills[defence_side]['attribute'], skills[attack_side]['attribute']])
        if element_add_attack >= 0:
            # 避免防御减伤
            pass
        else:
            element_add_attack = 0
        injury = skills[attack_side]['attack'] + element_add_attack - skills[defence_side]['defence']
        # 确定本体对应技能
        i = -1
        while (players[defence_player]['player_skill'][skills[defence_side]['attribute']][i]
               < skills[defence_side]['skill_point']):
            i = i - 1
            # 确定最小
        else:
            # 扣技能点
            if injury >= 0:
                deduct_shield = injury
                lost_skill_point = players[defence_player]['player_skill'][skills[defence_side]['attribute']][i]
            else:

                if skills[attack_side]['attack'] + element_add_attack >= ceil(
                        skills[defence_side]['defence'] / 2):
                    lost_skill_point = (
                            players[defence_player]['player_skill'][skills[defence_side]['attribute']][i] / 2 +
                            skills[defence_side]['skill_point']
                    )
                    if lost_skill_point > players[defence_player]['player_skill'][skills[defence_side]['attribute']][i]:
                        lost_skill_point = players[defence_player]['player_skill'][skills[defence_side]['attribute']][i]
                    else:
                        pass
                else:
                    lost_skill_point = (skills[defence_side]['skill_point'])
                deduct_shield = 0

    def character_skill():
        element_add_attack = int(element_dataframe.at[
                                     characters[defence_side]['attribute'], skills[attack_side]['attribute']])
        if element_add_attack >= 0:
            # 避免防御减伤
            pass
        else:
            element_add_attack = 0
        injury = (skills[attack_side]['attack'] + element_add_attack -
                  characters[defence_side]['defence'])
        if injury >= 0:
            deduct_shield = injury
            lost_skill_point = characters[defence_side]['skill_point']
        elif injury <= 0:
            if (skills[attack_side]['attack'] + element_add_attack >=
                    ceil(characters[defence_side]['defence'] / 2)):
                lost_skill_point = characters[defence_side]['skill_point'] / 2
                deduct_shield = 0
            else:
                players[defence_player]['player_skill'][characters[defence_side]['attribute']].append(
                    characters[defence_side]['skill_point'])
                lost_skill_point = 0
                deduct_shield = 0

    def character_character():
        element_add_attack = int(element_dataframe.at[
                                     characters[defence_side]['attribute'], characters[attack_side]['attribute']])
        if element_add_attack >= 0:
            # 避免防御减伤
            pass
        else:
            element_add_attack = 0
        injury = characters[attack_side]['attack'] + element_add_attack - characters[defence_side]['defence']
        if injury < 0:
            if (characters[attack_side]['attack'] + element_add_attack >=
                    ceil(characters[defence_side]['defence'] / 2)):
                lost_skill_point = characters[defence_side]['skill_point'] / 2
                deduct_shield = 0
            else:
                players[defence_player]['player_skill'][characters[defence_side]['attribute']].append(
                    characters[defence_side]['skill_point'])
                lost_skill_point = 0
                deduct_shield = 0
        elif injury >= 0:
            if characters[attack_side]['cash'] == 1:
                deduct_shield = injury
                lost_skill_point = characters[defence_side]['skill_point']
            else:
                deduct_shield = 0
                lost_skill_point = characters[defence_side]['skill_point']

    def defence_skill():
        if defence_side in ['小防','中防','大防']:
            if ((defence_side=='小防' and skills[attack_side]['respective_defence']=='小防') or
                (defence_side=='中防' and skills[attack_side]['respective_defence']=='中防') or
                (defence_side=='大防' and skills[attack_side]['respective_defence']=='大防')
                ):
                deduct_shield=0
                lost_skill_point = 0
            else:
                deduct_shield=skills[attack_side]['attack']-defences[defence_side]['defence']
                if deduct_shield<0:
                    deduct_shield=0
                else:
                    deduct_shield=skills[attack_side]['attack']-defences[defence_side]['defence']
                lost_skill_point=0
        else:
            deduct_shield = skills[attack_side]['attack'] - defences[defence_side]['defence']
            if deduct_shield < 0:
                deduct_shield = 0
            else:
                deduct_shield = skills[attack_side]['attack'] - defences[defence_side]['defence']
            lost_skill_point = 0

    def defence_character():
        if attack_side in ['超逼', '胡烧', '吊吊', '驴驴', '尖逼', '刮风', '开花','金开','急驴'
                           '七彩驴','花仙','花王','八卦驴','黄金吊吊','黄金尖逼','黄金揉风']:
            #对有伤本体的特殊判定
            if defence_side=='小防':
                deduct_shield=0
                lost_skill_point=0
            else:
                deduct_shield=1
                lost_skill_point = 0
        else:
            deduct_shield=0
            lost_skill_point = 0

    def cash_any():
        if attack_side in list(skills.keys()):
            deduct_shield=skills[attack_side]['attack']
            players[defence_player]['cash']-=1
            lost_cash=True
            lost_skill_point = 0
        elif attack_side in list(characters.keys()):
            if attack_side in ['超逼', '胡烧', '吊吊', '驴驴', '尖逼', '刮风', '开花','金开','急驴'
                           '七彩驴','花仙','花王','八卦驴','黄金吊吊','黄金尖逼','黄金揉风']:
                deduct_shield=1
                lost_cash=True
                lost_skill_point = 0
            elif attack_side=='风雪':
                deduct_shield=0
                lost_cash=False
                lost_skill_point = 0
            else:
                deduct_shield=0
                lost_cash=True
                lost_skill_point = 0

    if defence_side in skills.keys() and attack_side in skills.keys():
        skill_skill()
    elif defence_side in characters.keys() and attack_side in skills.keys():
        character_skill()
    elif defence_side in characters.keys() and attack_side in characters.keys():
        character_character()
    elif defence_side in defences and attack_side in skills.keys():
        defence_skill()
    elif defence_side in defences and attack_side in characters.keys():
        defence_character()
    elif  defence_side=='cash':
        cash_any()
    return deduct_shield, lost_skill_point,

def settlement_attack(defence_side,defence_player,lost_shield,lost_skill_point,lost_cash):
    #下面是伤害结算函数

    if defence_side in skills.keys() :
        i = -1
        while (players[defence_player]['player_skill'][skills[defence_side]['attribute']][i]
            < skills[defence_side]['skill_point']):
            i = i - 1
        # 确定最小
        else:
            players[defence_player]['shield']-=lost_shield
            players[defence_player]['player_skill'][skills[defence_side]['attribute']][i]-=(
                lost_skill_point)
    elif defence_side in characters.keys() :
            players[defence_player]['shield']-=lost_shield
            players[defence_player]['player_skill'][characters[defence_side]['attribute']][-1]-=(
                lost_skill_point)
    else:
        players[defence_player]['shield']-=lost_shield
        if defence_side =='cash':
            if lost_cash:
                players[defence_player]['cash']-=1
            else:
                pass

def create_basic_information():
    element_dataframe = create_attribute_dataframe()
    characters = create_characters()
    skills = create_skills()
    defences = create_defences()
    # special_defences=create_special_defences()
    return element_dataframe, characters, skills,defences

def input_player_information():
    #人数检查
    player_number = int(input('输入玩家人数！'))
    while player_number <= 1:
        print('hyw？和鬼博弈吗？')
        player_number = int(input('输入玩家人数！'))
    else:
        pass
    #盾量检查
    shield = int(input('输入玩家盾量'))
    while shield < 0:
        print('干什么！你想开局就寄吗？')
        shield = int(input('输入玩家盾量'))
    else:
        pass
    #名称检查
    name_list = []
    for i in range(1, player_number + 1):
        a = input(f'请第{i}名玩家输入称谓')
        name_list.append(a)
    while len(name_list)>len(set(name_list)):
        print('禁止输入重复名称！')
        name_list=[]
        for i in range(1, player_number + 1):
            a = input(f'请第{i}名玩家输入称谓')
            name_list.append(a)
    else:
        pass

    return player_number,shield, name_list

def prevent_error_card():
    all_name_list = ['超逼', '胡烧', '吊吊', '驴驴', '尖逼', '刮风', '开花', '风雪', '嘎水',
                     '森林', '急驴', '月神', '飓风', '金开', '摸摸', '歹虎', '冰山', '力莲',
                     '大森', '七彩驴', '机械神', '两盾', '花仙', '金刚', '彪龙', '猛虎', '风雨雷电',
                     '雷暴', '黄金吊吊', '八卦驴', '黄金尖逼', '黄金揉风', '花王', '毒王', '大火龙',
                     '小破', '小霆', '小砸', '小驴（占位1）', '小杀', '一批（占位1)', '小单拍', '破空',
                     '雷霆', '绝砸', '小驴（占位3）', '惊涛', '三批（占位3）', '大单拍', '开山', '泡泡',
                     '戒齿', '淬砍', '二莲', '死砸', '小驴（占位6）', '鬼影', '六批（占位6）', '双拍',
                     '一炸', '莲荡', '暴挖', '寒流', '四莲', '森罗万象', '小驴(占位12）', '鬼哭',
                     '千刀（占位12）', '四拍', '三炸', '龙王异次元', '下山', '双寒', '八莲', '双重森罗万象',
                     '小驴(占位100）', '双鬼', '二刀（占位24）', '八拍', '六炸', '双重龙王异次元', '双重下山',
                     '小防', '中防', '大防', '一气万能挡', '二气万能挡', '三气万能挡', 'cash']
    for i in range(1,201):
        all_name_list.append(f'{i}轰')
    global card_list
    right_total_name_judge = False
    while not right_total_name_judge:
        card_list = player_card(player_number)  # 记录出招表
        right_name_judge_list = []
        for i in card_list:
            if i in all_name_list:
                right_name_judge_list.append(True)
            else:
                right_name_judge_list.append(False)
                print('存在错误名称！请重新输入！')
                break
        right_total_name_judge = all(right_name_judge_list)

def game_main():
    global players_shield_list
    def game_run():
        timely_list = list(players.keys())
        judgment_number = 1
        while judgment_number <= player_number:
            # 每循环一次结算一名玩家
            lost_cash = False
            defence_player = timely_list[judgment_number - 1]
            defence_side_skill = card_list[judgment_number - 1]
            # 循环结束取最大值

            deduct_shield_list = []
            lost_skill_point_list = []
            for i, n in zip(timely_list, range(1, player_number + 1)):
                # 遍历所有玩家
                if i != defence_player:
                    # 他人结算
                    judge_symbol = judge_attack(defence_side_skill, card_list[n - 1])
                    if judge_symbol:
                        deduct_shield1, lost_skill_point1 = (calculate_attack
                                                             (defence_side_skill, card_list[n - 1], defence_player))
                        lost_skill_point_list.append(lost_skill_point1)
                        deduct_shield_list.append(deduct_shield1)
                    else:
                        if card_list[judgment_number - 1] in skills:
                            print('a')
                            lost_skill_point_list.append(skills[card_list[judgment_number - 1]]['skill_point'])
                        else:
                            lost_skill_point_list.append(0)
                        deduct_shield_list.append(0)
                elif i == defence_player:
                    # 避免自己结算自己
                    pass

            max_deduct_shield = max(deduct_shield_list)
            max_lost_skill_point = max(lost_skill_point_list)
            settlement_attack(defence_side_skill, defence_player,
                              max_deduct_shield, max_lost_skill_point, lost_cash)
            judgment_number += 1

    '''子函数结束'''

    while all(x >= 0 for x in players_shield_list):
        '''防止错误名称卡片'''
        prevent_error_card()

        '''这里是憋死处理部分'''
        check_judge_list, false_player_name_list = check_card(card_list, players)
        check_judge = all(check_judge_list)
        if check_judge:
            pass
        else:
            for i in false_player_name_list:
                print(f'{i}憋死，游戏结束')
            break

        '''这里是游戏运转核心逻辑！'''
        game_run()
        '''选择是否显示玩家状态'''
        print(players)
        # 计算盾量
        players_shield_list = []
        for i in players.values():
            players_shield_list.append(i['shield'])
        print(players_shield_list)
        '''选择是否公布玩家盾量'''

    else:
        print('游戏结束！')
        for name, shield in zip(name_list, players_shield_list):
            if shield >= 0:
                pass
            elif shield < 0:
                print(f'{name}死亡！')
                print('游戏结束！')
                break
    print('欢迎下次游玩！')

#===============主程序入口================
if __name__=='__main__':
    card_list = []
    #初始化游戏数据
    element_dataframe, characters, skills, defences = create_basic_information()

    #创建玩家
    player_number, shield, name_list = input_player_information()
    players_shield_list, players = create_players(shield, name_list)

    print('游戏初始化成功！')
    print(players)

    game_main()