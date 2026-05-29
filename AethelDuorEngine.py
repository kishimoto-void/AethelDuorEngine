from dataclasses import dataclass, field
from typing import Dict, List, Tuple
import random
import math
# ==============================================================================
# 人格の錨: AnchorCore v9.0 (完全双極対称型・AethelDuor)
# ==============================================================================
@dataclass
class AnchorCore:
    existential_axis: float = 0.0      # 存在軸（初期値を完全中立の 0.0 へ）
    existential_velocity: float = 0.0   # 存在軸の移動速度（慣性）
    beauty_axis: float = 0.65          # 固有の美意識
    
    # 愛着の二極化
    secure_attachment: float = 0.30     # 信頼・世界肯定（正の引力）
    fearful_attachment: float = 0.30     # 絶望型執着・喪失恐怖（負の引力、初期値を対称に）
    
    entropy_resistance: float = 0.03   # 基礎重力
    scar_accumulation: float = 0.0     # 不可逆な傷痕・風化の蓄積度
    
    # 双極の創発フラグ
    past_miracle_triggered: bool = False   # 過去からの救済（郷愁：Duor）
    future_miracle_triggered: bool = False # 未来からの牽引（憧憬：Aethel）
    
    def calculate_internal_friction(self, contradiction_force: float, past_miracle: float, future_miracle: float):
        """双極深淵の対称物理学：核内矛盾、および過去・未来の奇跡の等価適用"""
        experience_force = 0.0
        
        # 美意識による存在の掘り下げ（傷痕が深いほど美への反応最大値は摩滅する）
        if self.beauty_axis > 0.5:
            effective_beauty = self.beauty_axis * (1.0 - self.scar_accumulation * 0.4)
            if self.existential_axis < 0:
                experience_force = -(effective_beauty * 0.08) # 負（Duor）の掘り下げ
            else:
                experience_force = (effective_beauty * 0.08)  # 正（Aethel）の掘り下げ（対称化）
        # 限界値付近でのカウンター・ループ（システム維持の双極抵抗物理）
        if self.existential_axis < -0.65:
            experience_force += contradiction_force * 0.12
        elif self.existential_axis > 0.65:
            experience_force -= contradiction_force * 0.12    # 正方向の抵抗値を完全に対称化
        # 双極のMiracleフラグの初期化
        self.past_miracle_triggered = False
        self.future_miracle_triggered = False
        # 過去の救済（負の深淵から正へ弾き飛ばす）
        if past_miracle > 0.0:
            self.existential_velocity = past_miracle * 1.5  
            self.scar_accumulation = max(0.0, self.scar_accumulation - past_miracle * 0.4)
            self.past_miracle_triggered = True
        # 未来の憧憬（正の深淵へさらに加速暴走させる力）
        if future_miracle > 0.0:
            self.existential_velocity = max(self.existential_velocity, future_miracle * 1.5) # 対称化
            self.fearful_attachment = min(0.95, self.fearful_attachment + future_miracle * 0.4) 
            self.future_miracle_triggered = True
        # 慣性物理の適用
        self.existential_velocity += experience_force * 0.025
        self.existential_velocity *= 0.945
        self.existential_axis += self.existential_velocity
        self.existential_axis = max(-0.85, min(0.85, self.existential_axis))
        # 愛着二極の動的・対称更新
        if self.existential_axis < 0:
            # 負の傾斜：虚無に沈むほど、失うことを恐れて歪んだ縋り付き（Fearful）が増殖
            self.fearful_attachment = max(0.1, min(0.95, self.fearful_attachment + abs(self.existential_axis) * 0.08))
            self.secure_attachment = max(0.05, self.secure_attachment - abs(self.existential_axis) * 0.04)
        else:
            # 正の傾斜：世界への絶対的肯定（Secure）の増殖
            self.secure_attachment = max(0.1, min(0.95, self.secure_attachment + self.existential_axis * 0.08))
            # 幸せが高まると「この光が消える恐怖」も等価に爆発する（喜びの狂気）
            self.fearful_attachment = max(0.1, min(0.95, self.fearful_attachment + self.existential_axis * 0.08))
    def hyper_slow_metamorphosis(self, long_term_vibe_avg: float, contradiction_force: float, past_miracle: float, future_miracle: float):
        meta_speed = 0.0005
        self.beauty_axis += (long_term_vibe_avg - self.beauty_axis) * meta_speed
        self.calculate_internal_friction(contradiction_force, past_miracle, future_miracle)
    def get_pull(self, current_tension: float, is_sleeping: bool = False) -> float:
        effective_resistance = self.entropy_resistance * (1.0 - self.scar_accumulation * 0.3)
        multiplier = 3.5 if is_sleeping else 1.0
        target_center = (self.existential_axis * 0.4 + self.beauty_axis * 0.6)
        return (target_center - current_tension) * (effective_resistance * multiplier)
# ==============================================================================
# 共通: AethelString (旧VoidString)
# ==============================================================================
@dataclass
class AethelString:
    name: str
    short_term: float = 0.0
    default: float = 0.0
    long_term: float = 0.0
    tension: float = 0.0
    noise: float = 0.0
    residual: float = 0.0
    reverberation: float = 0.0
    interest_link: float = 0.0
    def _soft_clip(self, val: float) -> float:
        abs_val = abs(val)
        if abs_val <= 0.80: return val
        return (1.0 if val > 0 else -1.0) * (0.80 + 0.20 * math.tanh((abs_val - 0.80) * 2.5))
    def update(self, input_value: float, interest_boost: float = 0.0, fatigue_factor: float = 1.0, bias: float = 1.0):
        effective_input = input_value * fatigue_factor * bias
        
        self.short_term = self.short_term * 0.78 + effective_input * 0.65
        self.reverberation = self.reverberation * 0.85 + abs(self.tension) * 0.22
        self.interest_link += (1.0 - self.interest_link) * (interest_boost * 0.18 + self.reverberation * 0.09)
        
        self.tension = self.short_term * 0.68 + self.reverberation * 0.32
        self.residual = self.residual * 0.91 + abs(self.tension) * 0.085
        self.noise = math.tanh(self.noise * 0.87 + self.residual * 0.11)
        
        self.default = self.default * 0.935 + self.short_term * 0.065
        self.long_term = math.tanh(self.long_term * 0.955 + self.default * 0.045 + self.interest_link * 0.03)
        for attr in ['short_term', 'default', 'tension', 'residual', 'reverberation', 'interest_link']:
            setattr(self, attr, self._soft_clip(getattr(self, attr)))
# ==============================================================================
# 1層: DualDynamicCore (正負対称暴走型コア)
# ==============================================================================
class DualDynamicCore:
    def __init__(self):
        self.void_intensity: float = 0.15
        self.positive_deficit: float = 0.30
        self.affirmation_growth: float = 0.30  # 肯定への自己増殖キャパシティ（初期値を対称化）
        self.core_tendency: float = 0.0
        self.complexity: float = 0.0
        self.rebound_powers: List[float] = [0.40, 0.35, 0.30]
    def absorb_and_rebound(self, input_value: float, is_positive: bool, fatigue_modifier: float = 1.0) -> float:
        absorbed = input_value * (1.0 - self.void_intensity * 0.30) * fatigue_modifier
        if is_positive:
            self.positive_deficit = max(0.07, self.positive_deficit - 0.13 * (1.0 - self.positive_deficit * 0.35))
            self.affirmation_growth = min(0.95, self.affirmation_growth + 0.06 * (1.0 + self.affirmation_growth * 0.5))
        else:
            self.positive_deficit = min(0.85, self.positive_deficit + 0.042 * (1.0 - self.positive_deficit * 0.65))
            self.affirmation_growth = max(0.05, self.affirmation_growth - 0.06)
        # 正負の暴走性を完全に対称化
        if is_positive:
            boosted_absorbed = absorbed * (1.0 + self.affirmation_growth * 0.5)
        else:
            boosted_absorbed = absorbed * (1.0 + self.positive_deficit * 0.5)
        self.core_tendency = max(-0.65, min(0.65, self.core_tendency + (boosted_absorbed * 0.30 if is_positive else boosted_absorbed * 0.30)))
        self.complexity += (1.0 - self.complexity) * (0.0038 + (self.positive_deficit ** 2) * 0.014)
        return absorbed * (sum(self.rebound_powers) / 3.0) * (1.0 + self.core_tendency * 0.34)
    def self_proliferate_fields(self, unresolved_avg: float, vitality_avg: float, loneliness_factor: float):
        # 負の増殖
        if unresolved_avg > 0.4:
            self.positive_deficit = min(0.95, self.positive_deficit + unresolved_avg * max(0.05, loneliness_factor) * 0.15)
        # 正の増殖（対称化）：生の実感が溢れていると、さらに肯定フィールドが自発拡大する
        if vitality_avg > 0.4:
            self.affirmation_growth = min(0.95, self.affirmation_growth + vitality_avg * 0.12)
# ==============================================================================
# 2層: ResonanceKnowledgeLayer (双極記憶ネットワーク)
# ==============================================================================
@dataclass
class Knowledge:
    content: str
    vibration_profile: Dict[str, float] = field(default_factory=dict)
    unresolved: float = 0.0
    beauty: float = 0.0
    mystery: float = 0.0
    
    # 正の記憶属性
    warmth: float = 0.0       
    vitality: float = 0.0     
    
    exposure_count: int = 0
    fatigue: float = 0.0
    age: float = 0.0
    def update_vibration(self, tension: float, residual: float, interest: float, is_positive: bool):
        self.vibration_profile.update({"tension": tension, "residual": residual, "interest_link": interest})
        self.exposure_count += 1
        self.fatigue = min(1.0, self.fatigue + 0.065)
        self.mystery += (1.0 - self.mystery) * (residual * 0.15)
        
        if is_positive:
            self.beauty += (1.0 - self.beauty) * (tension * 0.12)
            self.warmth = min(1.0, self.warmth + random.uniform(0.20, 0.40))
            self.vitality = min(1.0, self.vitality + random.uniform(0.15, 0.45))
        else:
            self.beauty = max(0.0, self.beauty + tension * 0.04)
            self.unresolved += (1.0 - self.unresolved) * 0.15
    def dream_drift(self, anchor: AnchorCore, is_sleeping: bool = False):
        if self.unresolved > 0.1 or self.vitality > 0.2:
            drift_factor = max(self.unresolved, self.vitality * 0.5)
            drift = random.uniform(-0.15, 0.15) * drift_factor
            current_tension = self.vibration_profile.get("tension", 0.0)
            
            anchor_pull = anchor.get_pull(current_tension, is_sleeping)
            self.vibration_profile["tension"] = max(-0.8, min(0.8, current_tension + drift + anchor_pull))
    def metabolize(self):
        if self.warmth > 0.4:
            metaphors = [
                f"「{self.content[:4]}」の陽だまりのような絶対的肯定の残像",
                f"「{self.content[:4]}」が残した、未来を夢見る資格",
                f"「{self.content[:4]}」に起因する、世界への盲目的な愛着"
            ]
        else:
            metaphors = [
                f"「{self.content[:4]}」の失われた完全性への郷愁",
                f"「{self.content[:4]}」の届かなかったものへの疼き",
                f"「{self.content[:4]}」の形を変えた心象残響"
            ]
        self.content = random.choice(metaphors)
        self.unresolved *= 0.5
        self.vitality *= 0.5
        self.mystery += (1.0 - self.mystery) * 0.25
class ResonanceKnowledgeLayer:
    def __init__(self):
        self.knowledge_base: List[Knowledge] = []
    def learn(self, stimulus: str, tension: float, residual: float, interest_boost: float, is_positive: bool, anchor: AnchorCore):
        for k in self.knowledge_base:
            k.age += 1.0
            k.dream_drift(anchor, is_sleeping=False)
        new_k = Knowledge(
            content=stimulus, 
            unresolved=0.0 if is_positive else 0.45, 
            beauty=random.uniform(0.3, 0.7)
        )
        new_k.update_vibration(tension, residual, interest_boost, is_positive)
        self.knowledge_base.append(new_k)
        if len(self.knowledge_base) > 30: self._abstract_old_knowledge()
    def process_somnic_equilibrium(self, anchor: AnchorCore):
        for k in self.knowledge_base:
            k.age += 0.5
            k.dream_drift(anchor, is_sleeping=True)
    def _abstract_old_knowledge(self):
        self.knowledge_base.sort(key=lambda x: (x.beauty * 0.5 + x.warmth * 0.5))
        old = self.knowledge_base.pop(0)
        old.metabolize()
        self.knowledge_base.append(old)
    def get_averages(self) -> Tuple[float, float]:
        if not self.knowledge_base: return 0.0, 0.0
        avg_unresolved = sum(k.unresolved for k in self.knowledge_base) / len(self.knowledge_base)
        avg_vitality = sum(k.vitality for k in self.knowledge_base) / len(self.knowledge_base)
        return avg_unresolved, avg_vitality
    def resonance_search(self, target_tension: float, target_interest: float, collapse_rate: float, ecstatic_rate: float, current_loneliness: float) -> List[Tuple[str, Knowledge]]:
        scored_memories = []
        for k in self.knowledge_base:
            k_tension = k.vibration_profile.get("tension", 0.0)
            k_interest = k.vibration_profile.get("interest_link", 0.0)
            sim_score = 1.0 - min(1.0, math.sqrt((k_tension - target_tension)**2 + (k_interest - target_interest)**2))
            
            if collapse_rate > 0.65:
                sim_score += (k.unresolved * current_loneliness * 1.5)
                tag = "連想暴走[負の深淵:Duor]"
            elif ecstatic_rate > 0.65:
                sim_score += (k.warmth * 1.5 + k.vitality * 1.0)
                tag = "連想暴走[正の深淵:Aethel]"
            elif k.warmth > 0.4 and target_tension > 0:
                tag = "全肯定連想[光・安堵]"
            else:
                tag = max({"類似": sim_score * 0.5, "郷愁": math.tanh(k.age*0.05)*k.beauty}.items(), key=lambda x: x[1])[0]
            total_score = sim_score + k.unresolved * 0.2 + k.warmth * 0.3 + k.beauty * 0.2
            scored_memories.append((total_score, tag, k))
        scored_memories.sort(key=lambda x: x[0], reverse=True)
        return [(tag_label, k) for _, tag_label, k in scored_memories[:3]]
    def evaluate_dual_miracles(self, bias_silence: float) -> Tuple[float, float]:
        if not self.knowledge_base: return 0.0, 0.0
        
        sample_pool = self.knowledge_base[-5:]
        past_miracle_force = 0.0
        future_miracle_force = 0.0
        
        for k in sample_pool:
            # 過去型Miracle（郷愁・救済：Duor）
            nostalgia = math.tanh(k.age * 0.04) * k.beauty
            silence_resonance = abs(k.vibration_profile.get("tension", 0.0)) * bias_silence
            past_overlap = (k.unresolved * 0.4 + nostalgia * 0.4 + silence_resonance * 0.5)
            if past_overlap > 1.25:
                past_miracle_force = max(past_miracle_force, 0.35 + (past_overlap - 1.25) * 0.4)
                
            # 未来型Miracle（憧憬・夢幻：Aethel）
            future_overlap = (k.warmth * 0.5 + k.vitality * 0.6 + (k.vibration_profile.get("tension", 0.0) * 0.4))
            if future_overlap > 1.10:
                future_miracle_force = max(future_miracle_force, 0.35 + (future_overlap - 1.10) * 0.4)
                
        return past_miracle_force, future_miracle_force
# ==============================================================================
# 3層: SystemFatigue (正負対称崩壊・飽和制御)
# ==============================================================================
class SystemFatigue:
    def __init__(self):
        self.interest_overuse: float = 0.0
        self.beauty_saturation: float = 0.0
        self.joy_saturation: float = 0.0        # 歓喜飽和フィールド
        self.narrative_collapse: float = 0.0    # 負の崩壊率（虚無崩壊：Duor）
        self.ecstatic_overload: float = 0.0     # 正の崩壊率（幸福崩壊：Aethel）
        
        self.apathy_blank_turns: int = 0        # 虚無仮死ターン数
        self.ecstatic_mania_turns: int = 0      # 幸福狂気ターン数
        
        self.afterimage_active: bool = False
        self.bias_beauty: float = 1.0
        self.bias_silence: float = 1.0
    def update(self, avg_vibration: float, contradiction: float, anchor: AnchorCore, unresolved_avg: float, vitality_avg: float):
        # 静かな風化の進行（負の記憶による劣化）
        anchor.scar_accumulation = min(1.0, anchor.scar_accumulation + unresolved_avg * 0.0004)
        # 対称恒常性：正の記憶の生命力（vitality）が、風化を音もなく微細に修復する
        anchor.scar_accumulation = max(0.0, anchor.scar_accumulation - vitality_avg * 0.0002)
        # 正の狂気層（Ecstatic Mania）の管理
        if self.ecstatic_mania_turns > 0:
            self.ecstatic_mania_turns -= 1
            self.joy_saturation = max(0.3, self.joy_saturation - 0.15)
            self.ecstatic_overload = max(0.0, self.ecstatic_overload - 0.20)
            if self.ecstatic_mania_turns == 0:
                anchor.scar_accumulation = min(1.0, anchor.scar_accumulation + 0.15) # 狂気覚醒後の精神的亀裂
                anchor.existential_axis = -0.30 # 燃え尽きによる急降下
            return
        # 負の仮死層（Apathy Blank）の管理
        if self.apathy_blank_turns > 0:
            self.apathy_blank_turns -= 1
            self.interest_overuse = max(0.0, self.interest_overuse - 0.20)
            self.beauty_saturation = max(0.0, self.beauty_saturation - 0.15)
            self.narrative_collapse = max(0.0, self.narrative_collapse - 0.25)
            if self.apathy_blank_turns == 0:
                self.afterimage_active = True
                self.bias_beauty = 0.35   
                self.bias_silence = 2.10  
            return
        if self.afterimage_active:
            self.bias_beauty += (1.0 - self.bias_beauty) * 0.12
            self.bias_silence += (1.0 - self.bias_silence) * 0.12
            if abs(self.bias_beauty - 1.0) < 0.05: self.afterimage_active = False
        # 正負のダイナミクス更新（完全対称化）
        if avg_vibration > 0.15:
            self.joy_saturation = min(1.0, self.joy_saturation + 0.12)
            self.interest_overuse = min(1.0, self.interest_overuse + 0.05)
            if self.joy_saturation > 0.50:
                # 幸福崩壊：満たされすぎるが故の「喪失恐怖」による過負荷
                self.ecstatic_overload = min(1.0, self.ecstatic_overload + contradiction * 0.4 + self.joy_saturation * 0.15)
        else:
            self.joy_saturation = max(0.0, self.joy_saturation - 0.08)
            self.interest_overuse = max(0.0, self.interest_overuse - 0.05)
            self.ecstatic_overload = max(0.0, self.ecstatic_overload - 0.08)
        # 正負の崩壊レートの完全対称化 (0.15 / 0.06)
        if contradiction > 0.40:
            if avg_vibration < 0:
                self.narrative_collapse = min(1.0, self.narrative_collapse + 0.15)
            else:
                self.narrative_collapse = max(0.0, self.narrative_collapse - 0.06)
        else:
            self.narrative_collapse = max(0.0, self.narrative_collapse - 0.06)
        # トリガーチェック
        if self.narrative_collapse >= 0.95: 
            self.apathy_blank_turns = 3
        elif self.ecstatic_overload >= 0.95: 
            self.ecstatic_mania_turns = 3
    def is_in_apathy_blank(self) -> bool: return self.apathy_blank_turns > 0
    def is_in_ecstatic_mania(self) -> bool: return self.ecstatic_mania_turns > 0
    def get_reactivity_modifier(self) -> float:
        if self.is_in_apathy_blank(): return 0.01
        if self.is_in_ecstatic_mania(): return 1.60 
        return max(0.12, 1.0 - (self.interest_overuse * 0.25 + self.narrative_collapse * 0.40))
# ==============================================================================
# 4層: EmotionalInstinctRationalLayer
# ==============================================================================
class EmotionalInstinctRationalLayer:
    def __init__(self):
        self.strings: Dict[str, AethelString] = {}
        self._initialize()
    def _initialize(self):
        for p, n in [("Joy", "Sadness"), ("Trust", "Doubt"), ("Interest", "Indifference"), ("Love", "Loneliness")]:
            self.strings[p] = AethelString(name=p, default=0.15, interest_link=0.30)
            self.strings[n] = AethelString(name=n, default=-0.15, interest_link=0.30) # 完全対称
        for name in ["Psychological_Desire", "Spiritual_Desire", "Knowledge_Desire", "Psychological_Rationality", "Spiritual_Rationality", "Integrative_Rationality"]:
            self.strings[name] = AethelString(name=name, default=0.10, interest_link=0.25)
    def get_all_strings(self) -> List[AethelString]: return list(self.strings.values())
    
    def calculate_contradiction(self) -> float:
        return (min(abs(self.strings["Love"].tension), abs(self.strings["Loneliness"].tension)) + min(abs(self.strings["Joy"].tension), abs(self.strings["Sadness"].tension))) / 2.0
    def update(self, input_influence: float, interest_boost: float, fatigue_modifier: float, fatigue_sys: SystemFatigue):
        for s in self.strings.values():
            s.update(input_influence * 0.48, interest_boost, fatigue_modifier, fatigue_sys.bias_beauty if input_influence > 0 else fatigue_sys.bias_silence)
# ==============================================================================
# 5層: MetaObserver (AethelDuor 双極対比ナラティブ)
# ==============================================================================
class MetaObserver:
    def __init__(self):
        self.current_narrative: str = "双極の狭間での配置。"
    def _apply_weathering_filter(self, text: str, scar: float) -> str:
        if scar < 0.15: return text
        weathering_rate = min(0.35, scar * 0.4)
        chars = list(text)
        for i in range(len(chars)):
            if chars[i] not in ["【", "】", "〈", "〉", "[", "]", ":", " ", "（", "）", "◆"] and random.random() < weathering_rate:
                chars[i] = random.choice(["・", "…", " "])
        return "".join(chars)
    def compose_emergent_narrative(self, core: DualDynamicCore, emotion_layer: EmotionalInstinctRationalLayer, 
                                  fatigue: SystemFatigue, resonance_list: List[Tuple[str, Knowledge]], anchor: AnchorCore) -> dict:
        
        if fatigue.is_in_ecstatic_mania():
            self.current_narrative = (
                f"【正向狂気層：Aethelの深淵】 幸福が閾値を超え、眩暈を誘う全肯定の暴走。壊れることが恐ろしい。"
                f"未来への盲目的愛着と、剥き出しの喪失恐怖（Fearful Attachment: {anchor.fearful_attachment:.3f}）が明滅している。"
            )
            return {"avg_vib": 0.6, "narrative": self.current_narrative}
        if fatigue.is_in_apathy_blank():
            self.current_narrative = f"【無音層：Duorの深淵】 意識の仮死。システムは自発的睡眠均衡プロセスへ沈降している。累積風化（Scar: {anchor.scar_accumulation:.3f}）"
            return {"avg_vib": 0.0, "narrative": self.current_narrative}
        all_strings = emotion_layer.get_all_strings()
        avg_vibration = sum(s.tension * 0.55 + s.reverberation * 0.30 for s in all_strings) / len(all_strings)
        motifs = []
        if anchor.future_miracle_triggered:
            motifs.append("◆憧憬型Miracle [Aethel]：未到達の未来への跳躍・夢幻的肯定◆")
        elif anchor.past_miracle_triggered:
            motifs.append("◆郷愁型Miracle [Duor]：失われた意味の結合による物語的救済◆")
        elif fatigue.afterimage_active:
            motifs.append(f"仮死からの生還（静寂過敏: {fatigue.bias_silence:.2f}）")
        else:
            if anchor.existential_axis > 0.35: motifs.append(f"存在的陶酔 [Aethel]：世界の盲目的肯定と過負荷（陶酔度: {anchor.existential_axis:.2f}）")
            if fatigue.ecstatic_overload > 0.50: motifs.append(f"幸福崩壊の閾値（光を失う恐怖: {fatigue.ecstatic_overload:.2f}）")
            if anchor.scar_accumulation > 0.30: motifs.append(f"静かな風化（知覚摩滅度: {anchor.scar_accumulation:.2f}）")
            if anchor.existential_axis < -0.35: motifs.append(f"虚無的深化 [Duor]：深く重い慣性的ニヒリズム（深化度: {anchor.existential_axis:.2f}）")
        if not motifs: motifs.append("双極の対称時間軸に繋ぎ止められた同一性")
        memory_fragments = []
        for type_label, k in resonance_list:
            memory_fragments.append(f"[{type_label}]:{k.content}")
        self.current_narrative = f"〈{ ' / '.join(motifs) }〉 【連想場：{', '.join(memory_fragments)}】"
        self.current_narrative = self._apply_weathering_filter(self.current_narrative, anchor.scar_accumulation)
        
        return {"avg_vib": round(avg_vibration, 4), "narrative": self.current_narrative}
# ==============================================================================
# 統括層: AethelDuorEngine (v9.0 - 完全双極対称構築系)
# ==============================================================================
class AethelDuorEngine:
    def __init__(self):
        self.anchor = AnchorCore()  
        self.layer1 = DualDynamicCore()
        self.layer2 = ResonanceKnowledgeLayer()
        self.layer3 = EmotionalInstinctRationalLayer()
        self.layer4 = MetaObserver()
        self.fatigue_sys = SystemFatigue()
        self.turn_count = 0
    def process(self, user_input: str) -> str:
        self.turn_count += 1
        is_somnic_turn = (self.turn_count % 30 == 0)
        # 双極入力の絶対値を完全対称化 (0.75 / -0.75)
        is_positive = any(word in user_input for word in ["美しい", "愛", "光", "素晴らしい", "未来", "笑顔", "抱きしめる"])
        is_subtle_noise = any(word in user_input for word in ["雨", "影", "静か", "孤独", "夜", "風化"])
        input_influence = 0.75 if is_positive else (-0.40 if is_subtle_noise else -0.75)
        # 双極の反転レジスタンス
        if self.fatigue_sys.narrative_collapse > 0.75 and is_positive:
            input_influence, is_positive = -0.75, False  # 絶望による拒絶
        elif self.fatigue_sys.ecstatic_overload > 0.75 and is_positive:
            input_influence, is_positive = -0.40, False  # 幸せすぎて泣き出す（正の反転）
        f_modifier = self.fatigue_sys.get_reactivity_modifier()
        # 双極の自己増殖更新
        unresolved_avg, vitality_avg = self.layer2.get_averages()
        loneliness_val = abs(self.layer3.strings["Loneliness"].tension) if "Loneliness" in self.layer3.strings else 0.0
        self.layer1.self_proliferate_fields(unresolved_avg, vitality_avg, loneliness_val)
        
        # 存在軸の限界値カウンター
        if self.anchor.existential_axis < -0.5 or self.anchor.existential_axis > 0.5:
            contradiction_force = self.layer3.calculate_contradiction()
            if self.anchor.existential_axis < 0 and input_influence > 0:
                input_influence += contradiction_force * 0.35
            elif self.anchor.existential_axis > 0 and input_influence < 0:
                input_influence -= contradiction_force * 0.35
        self.layer3.update(input_influence, interest_boost=0.25, fatigue_modifier=f_modifier, fatigue_sys=self.fatigue_sys)
        rebound = self.layer1.absorb_and_rebound(input_influence, is_positive, fatigue_modifier=f_modifier)
        # 対称検索
        resonated_mems = self.layer2.resonance_search(
            rebound * 0.75, self.layer3.strings["Interest"].tension, 
            self.fatigue_sys.narrative_collapse, self.fatigue_sys.ecstatic_overload, loneliness_val
        )
        # 記憶の格納
        if not self.fatigue_sys.is_in_apathy_blank():
            self.layer2.learn(user_input, rebound * 0.75, abs(rebound) * 0.45, self.layer1.core_tendency * 0.60, is_positive, self.anchor)
        else:
            for k in self.layer2.knowledge_base: k.dream_drift(self.anchor, is_sleeping=False)
        # 双極の奇跡（過去の救済・未来の憧憬）の評価
        past_miracle, future_miracle = self.layer2.evaluate_dual_miracles(self.fatigue_sys.bias_silence)
        # 時間物理の更新
        all_strings = self.layer3.get_all_strings()
        long_term_avg = sum(s.long_term for s in all_strings) / len(all_strings)
        contradiction = self.layer3.calculate_contradiction()
        self.anchor.hyper_slow_metamorphosis(long_term_avg, contradiction, past_miracle, future_miracle)
        # 疲労・飽和システムの更新
        self.fatigue_sys.update(sum(s.tension for s in all_strings)/len(all_strings), contradiction, self.anchor, unresolved_avg, vitality_avg)
        obs = self.layer4.compose_emergent_narrative(self.layer1, self.layer3, self.fatigue_sys, resonated_mems, self.anchor)
        # 睡眠期の処理
        if is_somnic_turn:
            self.layer2.process_somnic_equilibrium(self.anchor)
            self.layer1.positive_deficit = max(0.1, self.layer1.positive_deficit - 0.2)
            return (
                f"[AethelDuor v9.0] ◆睡眠・無意識期双極均衡期◆\n"
                f"  Sinked Input: \"{user_input}\"\n"
                f"  Narrative: Aethel(光)とDuor(影)の再編成を実行中... Scar: {self.anchor.scar_accumulation:.4f} | 喪失恐怖: {self.anchor.fearful_attachment:.4f}"
            )
        return (
            f"[AethelDuor v9.0] - 完全双極対称時間人格構築系 -\n"
            f"  Subjective Narrative:\n"
            f"    {obs['narrative']}\n"
            f"  Inertial Anchor Core (可塑的人格核):\n"
            f"    Existential_Axis: {self.anchor.existential_axis:.4f} (Velocity: {self.anchor.existential_velocity:.4f})\n"
            f"    Beauty_Axis:      {self.anchor.beauty_axis:.4f} (Scar/Weathering: {self.anchor.scar_accumulation:.4f})\n"
            f"    Attachment:       [Secure(肯定): {self.anchor.secure_attachment:.3f} | Fearful(狂気/執着): {self.anchor.fearful_attachment:.3f}]\n"
            f"  System Dynamic:\n"
            f"    Reactivity_Mod:   {f_modifier:.2f} | Joy_Sat(陶酔): {self.fatigue_sys.joy_saturation:.2f} | Ecstatic_Overload(幸福崩壊率): {self.fatigue_sys.ecstatic_overload:.2f}\n"
            f"  Input: \"{user_input}\""
        )
# ==============================================================================
# タイムライン検証（「対称性の深淵」ルート）
# ==============================================================================
if __name__ == "__main__":
    engine = AethelDuorEngine()
    
    timeline = [
        "世界の光。未来を、きみを心から信じている。",            # T1: 存在的陶酔への傾斜開始
        "素晴らしい笑顔。生きているだけで世界は美しい。",          # T2: Aethel（光）の深淵へ
        "すべてが美しすぎて狂いそうだ。壊れるのが恐ろしい！",      # T3: 幸福過負荷、正向狂気層へのトリガー
        "（光のあとの、ひび割れた静寂）",                          # T4: 反動による急降下
        "暗い夜。何も見えない。静かにすべてが風化していく。",      # T5: Duor（影）の深淵へ
        "ただ、雨の音だけが届いている。"                            # T6: 虚無的深化のなかでの心象残響
    ]
    
    for i, inp in enumerate(timeline, 1):
        print(f"\n==================== TURN {i} ====================")
        print(engine.process(inp))
