import streamlit as st
import numpy as np
from datetime import datetime
import sympy

method=["Gauss Elimination","Gauss Jordan","Lagrange Interpolation","Euler's Method"]

st.title("STATISTICS AND NUMERICS",text_alignment="center")
st.markdown(f":blue[{datetime.now().replace(microsecond=0).ctime()}]",text_alignment="right")
st.sidebar.title("WELCOME🙋‍♂️",text_alignment="center")
a=st.sidebar.selectbox("SELECT METHOD⬇️",method)
info=st.sidebar.selectbox("Explore Here:👇",["Introduction","Calculator","How it works(Manual)","Sample Problem with answer"])

#ROW COLUMN INPUT
def row_col():
    global a_r,a_c,aug_mat,mat,ch_box,modulus
    a_r=st.number_input("Enter no.of rows for MAT_A:👇",value=1,min_value=1,placeholder="Rows..")
    a_c=st.number_input("Enter no.of columns for MAT_A👇:",value=1,min_value=1,placeholder="Columns..")
    st.divider()

    #MATRIX INPUT
    mat=[]
    for i in range(1,a_r+1):
        temp=[]
        for j in range(1,a_c+1):
            temp.append(st.number_input(f"Enter A{i}{j} element:👇",value=0.00,placeholder="Enter the element..."))
        temp.append(st.number_input(f"Enter B{i} element:👇",value=0.00,placeholder="Enter the element.."))
        st.divider()
        mat.append(temp)
    
    #AUGMENTED MATRIX
    aug_mat=np.array(mat)
    st.subheader("Augmented Matrix:")
    st.write(aug_mat)

    modulus=np.linalg.det(aug_mat[:,:-1])
    st.markdown(f"**Determinant of the MATRIX is :blue[:red-background[{modulus:.4f}]]**",text_alignment="center")
    st.divider()

    ch_box=st.checkbox("VIEW ANSWER...")

def gauss_step():
    global step,task1,task2,aug_mat
    head=f"Step {step}: R<sub>{task2+1}</sub> ➡️ R<sub>{task2+1}</sub> - ({aug_mat[task2,task1]})R<sub>{task1+1}</sub>"
    st.markdown(head,unsafe_allow_html=True)
    step+=1

    aug_mat[task2]=(aug_mat[task2])-(aug_mat[task2,task1]*aug_mat[task1])
    st.write(aug_mat)

def gauss():
    row_col()
    global step,aug_mat,mat

    if ch_box:
        step=1
        n=min([a_r,a_c])

        if a_c!=a_r:
            st.write("It is non-square matrix...They may have infinitely many solutions")
        elif abs(modulus)<1e-10:
            st.write("Determinant of given matrix is 0. They may have no/infinitely_many solution(s)")

        for task1 in range(n):
            if aug_mat[task1,task1]!=0:
                head=f"Step {step}: R<sub>{task1+1}</sub> ➡️ R<sub>{task1+1}</sub> / ({aug_mat[task1,task1]})"
                st.markdown(head,unsafe_allow_html=True)
                step+=1
                aug_mat[task1]/=aug_mat[task1,task1]
                st.write(aug_mat)

            elif True:
                for i in list(aug_mat[task1:,task1]):
                    if i!=0:
                        mat=list(aug_mat)
                        j=task1
                        for k in mat[task1:][task1]:
                            if i==k:
                                break
                            j+=1

                        mat[task1],mat[j]=mat[j],mat[task1]
                        aug_mat=np.array(mat)

                        head=f"Step {step}: R<sub>{task1+1}</sub> ⬅️➡️ R<sub>{j+1}</sub>"
                        st.markdown(head,unsafe_allow_html=True)
                        step+=1

                        st.write(aug_mat)

                        head=f"Step {step}: R<sub>{task1+1}</sub> ➡️ R<sub>{task1+1}</sub> / ({aug_mat[task1,task1]})"
                        st.markdown(head,unsafe_allow_html=True)
                        step+=1
                        
                        aug_mat[task1]/=aug_mat[task1,task1]
                        st.write(aug_mat)
                        break
            if a=="Gauss Elimination":
                for task2 in range(n):
                    if task2!=task1 and task2>task1:
                        if aug_mat[task2,task1]!=0:
                            gauss_step()

            else:
                for task2 in range(n):
                    if task2!=task1:
                        if aug_mat[task2,task1]!=0:
                            gauss_step()

        st.divider()
        if not any(list(aug_mat[-1])):
            st.success("The system is consistent and they have infinitely_many solutions ...")
        elif not any(list(aug_mat[-1,:-1])):
            if aug_mat[-1,-1]!=0:
                st.warning("No solutions i.e the system is inconsistent...")
        else:
            st.success("The system is consistent and they have unique solution...")
            if a=="Gauss Elimination":
                st.markdown(":orange[By substituting the values , we get the solutions...]")
                st.success(f"The Solutions are {np.linalg.solve(aug_mat[:,:-1],aug_mat[:,-1])} respectively")
            else:
                st.success(f"The Solutions are {aug_mat[:,-1]} respectively")

def lagrange():
    num=st.number_input("Enter No.of columns in table data ➡️ X and Y:",value=1,min_value=1)
    st.divider()
    X=[]
    Y=[]

    for i in range(num):
        x11=st.number_input(f"Enter X{i}👇")
        y11=st.number_input(f"Enter Y{i}👇")
        X.append(x11)
        Y.append(y11)
        st.divider()
    
    inp=st.selectbox("Enter the Variable:",["X","Y"])

    if inp=="X":
        xx=st.number_input("Enter X value:")
        val_tot=0
        for j in range(num):
            val_num=1
            val_den=1
            for i in X:
                if X.index(i)!=j:
                    val_num*=(xx-i)
                    val_den*=(X[j]-i)
            val_tot+=(val_num*Y[j])/val_den
        st.success(f"Y({xx})={round(val_tot,3)}")
    
    else:
        yy=st.number_input("Enter Y value:")
        val_tot=0
        for j in range(num):
            val_num=1
            val_den=1
            for i in Y:
                if Y.index(i)!=j:
                    val_num*=(yy-i)
                    val_den*=(Y[j]-i)
            val_tot+=(val_num*X[j])/val_den
        st.success(f"X({yy})={round(val_tot,4)}")

def tailor():
    equ=st.text_input("Enter the equation dy/dx =")
    x0=0
    y0=0

if a=="Lagrange Interpolation":
    if info=="Calculator":
        lagrange()
    elif info=="Introduction":
        pass
    elif info=="How it works(Manual)":
        pass
    elif info=="Sample Problem with answer":
        pass
    else:
        pass

elif a=="Gauss Elimination" or a=="Gauss Jordan":
    if info=="Calculator":
        gauss()
    elif info=="Introduction":
        pass
    elif info=="How it works(Manual)":
        pass
    elif info=="Sample Problem with answer":
        pass
    else:
        pass

else:
    if info=="Calculator":
        tailor()
    elif info=="Introduction":
        pass
    elif info=="How it works(Manual)":
        pass
    elif info=="Sample Problem with answer":
        pass
    else:
        pass