from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    ForeignKey,
    DateTime,
    JSON,
    Float
)
from datetime import datetime
from ..database import Base

class Word(Base):
    __tablename__ = "words"

    id = Column(Integer, primary_key=True, index=True)

    # 所属单词书
    book_id = Column(Integer, ForeignKey("word_books.id", ondelete="CASCADE"), nullable=False)

    # 基础信息
    word = Column(String(100), nullable=False, index=True)  # 单词本身
    part_of_speech = Column(String(50))  # 词性（n., v., adj.等）
    meaning = Column(Text)  # 中文释义
    definition = Column(Text)  # 英文释义
    phonetic_uk = Column(String(100))  # 英式音标
    phonetic_us = Column(String(100))  # 美式音标
    audio_uk = Column(String(255))  # 英式发音音频URL
    audio_us = Column(String(255))  # 美式发音音频URL

    # 例句数据
    example_sentence = Column(JSON)  # 例句
    example_translation = Column(Text)  # 例句翻译

    # 拓展词典数据（第三方API原始数据，例如牛津、有道、剑桥）
    dict_source = Column(String(50))  # 数据来源（"Youdao", "Cambridge", "Oxford"等）
    dict_raw_data = Column(JSON)  # 第三方词典的原始JSON（比如有道API结果）

    # AI 生成内容（后期使用GPT/Claude等）
    ai_explanation = Column(Text)  # AI生成的助记解释或场景
    ai_sentence = Column(Text)  # AI生成的例句
    ai_image = Column(String(255))  # AI生成的图片链接（比如DALL·E）

    # 学习辅助字段
    frequency = Column(Float, default=0.0)  # 高频词频率（用于推荐）
    difficulty = Column(Integer, default=0)  # 难度级别（1-5）
    tags = Column(JSON)  # 标签（如 ["CET4", "Business", "Verb"]）

    # 系统信息
    created_at = Column(DateTime, default=datetime.now())
    updated_at = Column(DateTime, default=datetime.now(), onupdate=datetime.now())
