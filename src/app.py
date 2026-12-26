import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from model import iris, X, y, X_train, X_test, y_train, y_test, train_model

st.set_page_config(page_title="Iris Lab | KNN", page_icon="🌿", layout="wide")
st.markdown('''<style>
.stApp {background:#f4f7fb;color:#172b45}
[data-testid="stMainBlockContainer"],.block-container{max-width:1350px;padding-top:2.5rem;padding-bottom:2rem}
[data-testid="stSidebar"]{background:#14243c}
[data-testid="stSidebar"] h1,[data-testid="stSidebar"] h2,[data-testid="stSidebar"] h3,[data-testid="stSidebar"] p,[data-testid="stSidebar"] label,[data-testid="stSidebar"] small{color:#e3edf9!important}
[data-testid="stSidebar"] [data-baseweb="select"] div{color:#172b45}
[data-testid="stSidebar"] hr{border-color:#3a4c65}
[data-testid="stMetric"]{background:white;border:1px solid #dce5ed;border-radius:14px;padding:16px 18px;box-shadow:0 3px 12px #182d4810}
[data-testid="stMetricValue"]{color:#087f75;font-size:2rem}
[data-testid="stVerticalBlockBorderWrapper"]{border-radius:14px;background:white}
.hero{background:linear-gradient(110deg,#14243c,#234c66);color:white;padding:26px 30px;border-radius:16px;margin-bottom:18px}
.hero h1{font-size:2rem;color:white;margin:4px 0 7px;padding:0}.hero p{color:#d2e3ee;margin:0}.eyebrow{font-size:.75rem;font-weight:700;letter-spacing:.15em;color:#85e1cd}
.brand{font-size:1.8rem;font-weight:800;color:white;letter-spacing:.04em}.brand-sub{font-size:.72rem;letter-spacing:.13em;color:#8cddd0;margin-bottom:14px}
.flower{width:100%;height:142px;object-fit:cover;border-radius:10px;background:#eaf0f4}
</style>''', unsafe_allow_html=True)

NAMES = iris.target_names
LABELS = ['Iris '+s.capitalize() for s in NAMES]
FEATURES = ['Chiều dài đài hoa','Chiều rộng đài hoa','Chiều dài cánh hoa','Chiều rộng cánh hoa']
PALETTE = ['#159c88','#5484c9','#9469bd']
PHOTO = [
 ('https://upload.wikimedia.org/wikipedia/commons/d/d9/Wild_iris_flower_iris_setosa.jpg','https://commons.wikimedia.org/wiki/File:Wild_iris_flower_iris_setosa.jpg','U.S. Fish and Wildlife Service'),
 ('https://upload.wikimedia.org/wikipedia/commons/c/cd/Iris_versicolor_FWS.jpg','https://commons.wikimedia.org/wiki/File:Iris_versicolor_FWS.jpg','U.S. Fish and Wildlife Service'),
 ('https://upload.wikimedia.org/wikipedia/commons/3/38/Iris_virginica_-_NRCS.jpg','https://commons.wikimedia.org/wiki/File:Iris_virginica_-_NRCS.jpg','USDA / NRCS')]
PAGES = ['Tổng quan','Dự đoán loại hoa','Khám phá dữ liệu','Đánh giá mô hình','So sánh thuật toán']

def header(title, subtitle):
    st.markdown(f'<div class="hero"><div class="eyebrow">IRIS LAB / MACHINE LEARNING</div><h1>{title}</h1><p>{subtitle}</p></div>', unsafe_allow_html=True)

def show_plot(fig):
    fig.tight_layout()
    st.pyplot(fig, use_container_width=False)
    plt.close(fig)

def csv_bytes(frame):
    return frame.to_csv(index=False).encode('utf-8-sig')

def flower_card(i):
    url, source, author = PHOTO[i]
    st.markdown(f'<img class="flower" src="{url}" alt="{LABELS[i]}">', unsafe_allow_html=True)
    st.markdown(f'**{LABELS[i]}**')
    st.caption(f'Ảnh: [{author} / Wikimedia Commons]({source})')

@st.cache_resource
def get_model(k, metric):
    return train_model(k, metric)

@st.cache_data
def cv_curve(metric):
    folds = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    rows=[]
    for n in range(1,22,2):
        estimator=make_pipeline(StandardScaler(),KNeighborsClassifier(n_neighbors=n,metric=metric))
        scores=cross_val_score(estimator,X_train,y_train,cv=folds,scoring='accuracy')
        rows.append({'K':n,'Trung bình (%)':scores.mean()*100,'Độ lệch chuẩn (%)':scores.std()*100})
    return pd.DataFrame(rows)

with st.sidebar:
    st.markdown('<div class="brand">IRIS LAB</div><div class="brand-sub">MACHINE LEARNING STUDIO</div>',unsafe_allow_html=True)
    page=st.radio('CHỨC NĂNG',PAGES)
    st.divider()
    st.subheader('Cấu hình KNN')
    k=st.slider('Số láng giềng K',1,21,3,2,key='k')
    metric=st.selectbox('Độ đo khoảng cách',['euclidean','manhattan','minkowski'],format_func=str.capitalize,key='metric')
    if metric=='minkowski':
        st.caption('p = 2 (tương đương Euclidean)')
    st.caption('Chuẩn hóa StandardScaler · Bỏ phiếu đồng đều')
    st.divider()
    st.markdown('**ĐỒ ÁN CƠ SỞ NGÀNH**\n\nPhạm Duy Khang\n\n110124090 · DA24TTC\n\nGVHD: ThS. Ngô Thanh Huy')
    st.caption('Đại học Trà Vinh · 2026')

model=get_model(k,metric)
y_pred=model.predict(X_test)
correct=int(np.sum(y_pred==y_test))
accuracy=accuracy_score(y_test,y_pred)
df=pd.DataFrame(X,columns=FEATURES)
df['Loài hoa']=np.asarray(LABELS)[y]
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.dpi':115})

if page=='Tổng quan':
    header('Hệ thống phân loại hoa Iris','Ứng dụng K-Nearest Neighbors · Phân tích và dự đoán dữ liệu')
    cols=st.columns(4)
    for col,(name,value) in zip(cols,[('Mẫu dữ liệu',len(X)),('Độ chính xác',f'{accuracy:.2%}'),('Loài hoa',3),('Láng giềng K',k)]):
        col.metric(name,value)
    left,right=st.columns([1.65,1])
    with left:
        with st.container(border=True):
            st.subheader('Phân bố các loài hoa')
            fig,ax=plt.subplots(figsize=(6.0,3.0))
            sns.scatterplot(data=df,x=FEATURES[2],y=FEATURES[3],hue='Loài hoa',palette=PALETTE,s=38,ax=ax)
            ax.set_xlabel('Chiều dài cánh hoa (cm)');ax.set_ylabel('Chiều rộng cánh hoa (cm)')
            ax.legend(fontsize=8,frameon=False);ax.grid(alpha=.15)
            show_plot(fig)
    with right:
        with st.container(border=True):
            st.subheader('Kết quả kiểm tra')
            fig,ax=plt.subplots(figsize=(3.2,2.55))
            ax.pie([correct,len(y_test)-correct],colors=['#159c88','#e4eaf0'],startangle=90,counterclock=False,wedgeprops={'width':.25,'edgecolor':'white'})
            ax.text(0,0,f'{accuracy:.2%}',ha='center',va='center',fontsize=18,fontweight='bold',color='#172b45')
            show_plot(fig)
            st.caption(f'{correct}/{len(y_test)} mẫu đúng · {len(X_train)} mẫu huấn luyện')
    st.subheader('Ba loài hoa trong bộ dữ liệu')
    for i,col in enumerate(st.columns(3)):
        with col:
            with st.container(border=True):
                flower_card(i)
                st.caption(f'{int(np.sum(y==i))} mẫu · 4 đặc trưng')
    st.caption('Ảnh minh họa cần kết nối Internet; thuật toán chạy hoàn toàn trên máy.')
    st.info('Quy trình: Nạp Iris → chia dữ liệu 80/20 → chuẩn hóa → tìm K láng giềng → bỏ phiếu → đánh giá.')

elif page=='Dự đoán loại hoa':
    header('Phân loại mẫu hoa','Nhập bốn kích thước (cm) và quan sát cách KNN đưa ra dự đoán.')
    left,right=st.columns([1,1.1])
    with left:
        with st.container(border=True):
            st.subheader('Thông số mẫu hoa')
            with st.form('predict'):
                a,b=st.columns(2)
                vals=[(a if i%2==0 else b).number_input(f'{f} (cm)',min_value=.1,max_value=30.,value=v,step=.1,format='%.1f') for i,(f,v) in enumerate(zip(FEATURES,[5.1,3.5,1.4,.2]))]
                submitted=st.form_submit_button('Phân loại ngay',type='primary',use_container_width=True)
            if submitted: st.session_state['last_sample']=vals
            st.caption('Khoảng cách tính trên các đặc trưng đã chuẩn hóa.')
    with right:
        with st.container(border=True):
            if 'last_sample' not in st.session_state:
                st.subheader('Kết quả dự đoán');st.info('Nhập số đo và bấm Phân loại ngay.')
            else:
                sample=np.array([st.session_state['last_sample']])
                pred=int(model.predict(sample)[0]);probs=model.predict_proba(sample)[0]
                st.success(f'Kết quả: {LABELS[pred]}')
                flower_card(pred)
                for label,p in zip(LABELS,probs):
                    st.write(f'{label} · {p:.1%}');st.progress(float(p))
                st.caption('Tỷ lệ phiếu không phải xác suất đã hiệu chỉnh.')
                if np.any(sample[0]<X_train.min(axis=0)) or np.any(sample[0]>X_train.max(axis=0)):
                    st.warning('Có số đo nằm ngoài phạm vi tập huấn luyện; dự đoán có thể kém tin cậy.')
    if 'last_sample' in st.session_state:
        sample=np.array([st.session_state['last_sample']])
        scaler=model.named_steps['standardscaler'];knn=model.named_steps['kneighborsclassifier']
        dist,idx=knn.kneighbors(scaler.transform(sample))
        neighbors=pd.DataFrame(X_train[idx[0]],columns=FEATURES)
        neighbors.insert(0,'Hạng',np.arange(1,k+1));neighbors['Loài hoa']=np.asarray(LABELS)[y_train[idx[0]]];neighbors['Khoảng cách']=dist[0]
        with st.container(border=True):
            st.subheader(f'{k} láng giềng gần nhất');st.dataframe(neighbors.round(4),hide_index=True,use_container_width=True)
            st.caption('KNN chọn lớp có nhiều phiếu nhất từ bảng láng giềng này.')
            output=pd.DataFrame(sample,columns=FEATURES);output['Dự đoán']=LABELS[int(model.predict(sample)[0])];output['K']=k;output['Độ đo']=metric
            st.download_button('Tải kết quả dự đoán CSV',csv_bytes(output),'du_doan_iris.csv','text/csv')

elif page=='Khám phá dữ liệu':
    header('Khám phá dữ liệu','150 mẫu Iris · 4 đặc trưng số · 3 lớp cân bằng')
    selected=st.multiselect('Lọc theo loài',LABELS,default=LABELS)
    subset=df[df['Loài hoa'].isin(selected)]
    left,right=st.columns([1.2,1])
    with left:
        with st.container(border=True):
            st.subheader('Phân bố đặc trưng')
            feature=st.selectbox('Chọn đặc trưng',FEATURES)
            if len(subset):
                fig,ax=plt.subplots(figsize=(5.5,3.1));sns.boxplot(data=subset,x='Loài hoa',y=feature,hue='Loài hoa',palette=dict(zip(LABELS,PALETTE)),legend=False,ax=ax);ax.set_xlabel('');ax.set_ylabel('cm');show_plot(fig)
            else: st.info('Hãy chọn ít nhất một loài.')
    with right:
        with st.container(border=True):
            st.subheader('Tương quan đặc trưng')
            if len(subset)>1:
                fig,ax=plt.subplots(figsize=(4.5,3.25));sns.heatmap(subset[FEATURES].corr(),annot=True,fmt='.2f',vmin=-1,vmax=1,cmap='vlag',xticklabels=['Dài đài','Rộng đài','Dài cánh','Rộng cánh'],yticklabels=['Dài đài','Rộng đài','Dài cánh','Rộng cánh'],ax=ax);ax.tick_params(axis='x',rotation=30);ax.tick_params(axis='y',rotation=0);show_plot(fig)
    st.subheader(f'Dữ liệu chi tiết · {len(subset)} mẫu');st.dataframe(subset,hide_index=True,use_container_width=True)
    st.download_button('Xuất dữ liệu CSV',csv_bytes(subset),'iris_data.csv','text/csv')
    if len(subset):
        with st.expander('Thống kê mô tả'): st.dataframe(subset[FEATURES].describe().round(3),use_container_width=True)

elif page=='Đánh giá mô hình':
    header('Đánh giá mô hình KNN',f'Tập kiểm tra độc lập · K = {k} · {metric.capitalize()}')
    c1,c2,c3=st.columns(3);c1.metric('Độ chính xác',f'{accuracy:.2%}');c2.metric('Dự đoán đúng',correct);c3.metric('Dự đoán sai',len(y_test)-correct)
    left,right=st.columns([1,1.2])
    with left:
        with st.container(border=True):
            st.subheader('Ma trận nhầm lẫn');fig,ax=plt.subplots(figsize=(4.6,3.5))
            sns.heatmap(confusion_matrix(y_test,y_pred,labels=[0,1,2]),annot=True,fmt='d',cmap='GnBu',cbar=False,square=True,xticklabels=NAMES,yticklabels=NAMES,ax=ax)
            ax.set_xlabel('Nhãn dự đoán');ax.set_ylabel('Nhãn thực tế');ax.tick_params(axis='x',rotation=0);ax.tick_params(axis='y',rotation=0);show_plot(fig)
    with right:
        with st.container(border=True):
            st.subheader('Chỉ số phân loại')
            report=pd.DataFrame(classification_report(y_test,y_pred,labels=[0,1,2],target_names=NAMES,output_dict=True,zero_division=0)).T.drop(index='accuracy')
            st.dataframe(report.round(3),use_container_width=True);st.caption('Precision · Recall · F1-score · Support')
    st.subheader('Các mẫu dự đoán sai')
    mask=y_test!=y_pred;errors=pd.DataFrame(X_test[mask],columns=FEATURES);errors['Thực tế']=np.asarray(LABELS)[y_test[mask]];errors['Dự đoán']=np.asarray(LABELS)[y_pred[mask]]
    if len(errors): st.dataframe(errors,hide_index=True,use_container_width=True)
    else: st.success('Không có mẫu bị phân loại sai trên tập kiểm tra này.')
    with st.container(border=True):
        st.subheader('Ảnh hưởng của tham số K')
        curve=cv_curve(metric);st.line_chart(curve.set_index('K')[['Trung bình (%)']],height=240)
        best=curve.loc[curve['Trung bình (%)'].idxmax()];st.caption(f'Kiểm định chéo 5-fold chỉ trên 120 mẫu huấn luyện. K tốt nhất trong các giá trị thử: {int(best["K"])} ({best["Trung bình (%)"]:.2f}%).')

else:
    header('So sánh thuật toán','Cùng bộ dữ liệu và cùng tập kiểm tra 30 mẫu')
    algorithms={'KNN':model,'SVM':make_pipeline(StandardScaler(),SVC()),'Decision Tree':DecisionTreeClassifier(random_state=42)}
    rows=[]
    for name,est in algorithms.items():
        if name!='KNN': est.fit(X_train,y_train)
        pred=est.predict(X_test);rows.append({'Thuật toán':name,'Độ chính xác (%)':accuracy_score(y_test,pred)*100,'Đúng':int(np.sum(pred==y_test)),'Sai':int(np.sum(pred!=y_test))})
    scores=pd.DataFrame(rows)
    left,right=st.columns([1,1])
    with left:
        with st.container(border=True):
            st.subheader('Độ chính xác');fig,ax=plt.subplots(figsize=(5,3.3));bars=ax.bar(scores['Thuật toán'],scores['Độ chính xác (%)'],color=PALETTE,width=.55);ax.bar_label(bars,fmt='%.2f%%',padding=4);ax.set_ylim(0,110);ax.set_ylabel('%');ax.grid(axis='y',alpha=.15);show_plot(fig)
    with right:
        with st.container(border=True):
            st.subheader('Bảng kết quả');st.dataframe(scores.round(2),hide_index=True,use_container_width=True);st.download_button('Tải bảng so sánh CSV',csv_bytes(scores),'so_sanh.csv','text/csv')
    st.info('Đây là kết quả trên một lần chia dữ liệu, không khẳng định thuật toán nào luôn tốt nhất. Không sử dụng tập kiểm tra để chọn K.')

st.divider()
st.caption('IRIS LAB • Đồ án cơ sở ngành • Phạm Duy Khang • 2026')
