# 올바른 순서로 import
import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import numpy as np

# 한글 폰트 설정
font_path = "fomts/NanumGothic-Regular.ttf"
fontprop = fm.FontProperties(fname=font_path)
plt.rcParams['font.family'] = fontprop.get_name()
plt.rcParams['axes.unicode_minus'] = False  # 마이너스 깨짐 방지
# 간단한 통계자료(평균, 중앙값, 표준편차) 계산 함수
import statistics

def simple_stats(data):
	"""
	리스트 data에 대해 평균, 중앙값, 표준편차를 반환합니다.
	"""
	if not data:
		return None
	return {
		'mean': statistics.mean(data),
		'median': statistics.median(data),
		'stdev': statistics.stdev(data) if len(data) > 1 else 0
	}


st.header("샘플 데이터 통계 및 시각화")
sample = [1, 2, 3, 4, 5]
st.write("샘플 데이터:", sample)
st.write("통계자료:", simple_stats(sample))

# 히스토그램 시각화
fig, ax = plt.subplots()
ax.hist(sample, bins=np.arange(min(sample), max(sample)+2)-0.5, edgecolor='black')
ax.set_title('샘플 데이터 히스토그램', fontproperties=fontprop)
ax.set_xlabel('값', fontproperties=fontprop)
ax.set_ylabel('빈도', fontproperties=fontprop)
st.pyplot(fig)
