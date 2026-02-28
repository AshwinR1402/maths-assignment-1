import streamlit as st
import numpy as np
from datetime import datetime
import pandas as pd 
import math
import sympy

e=math.e

method=["Gauss Elimination","Lagrange Interpolation","Taylor's Series"]

st.title("STATISTICS AND NUMERICS",text_alignment="center")
st.markdown(f":blue[{datetime.now().replace(microsecond=0).ctime()}]",text_alignment="right")
st.sidebar.title("WELCOME🙋‍♂️",text_alignment="center")
a=st.sidebar.selectbox("SELECT METHOD⬇️",method)
info=st.sidebar.selectbox("Explore Here:👇",["Introduction","Calculator"])

def gauss():
 
    st.title("Gaussian Elimination Method")

    rows = st.number_input("Enter number of equations (rows):", min_value=1, value=2)
    cols = st.number_input("Enter number of variables:", min_value=1, value=2)

    st.divider()

    matrix = []

    for i in range(rows):
        row = []
        for j in range(cols):
            val = st.number_input(f"A[{i+1}][{j+1}]", value=0.0, key=f"a{i}{j}")
            row.append(val)

        b_val = st.number_input(f"B[{i+1}]", value=0.0, key=f"b{i}")
        row.append(b_val)
        matrix.append(row)

    A = np.array(matrix, dtype=float)

    st.subheader("Augmented Matrix:")
    st.write(A)

    if st.checkbox("View Answer..."):

        step = 1
        n = min(rows, cols)

        for i in range(n):

            max_row = i + np.argmax(abs(A[i:, i]))
            if abs(A[max_row, i]) < 1e-10:
                continue

            if max_row != i:
                st.markdown(f"**Step {step}: Swap R{i+1} ↔ R{max_row+1}**")
                A[[i, max_row]] = A[[max_row, i]]
                st.write(A)
                step += 1

            pivot = A[i, i]
            if abs(pivot - 1) > 1e-10:
                st.markdown(f"**Step {step}: R{i+1} → R{i+1} / {pivot:.4f}**")
                A[i] = A[i] / pivot
                st.write(A)
                step += 1

            for j in range(i+1, rows):
                factor = A[j, i]
                if abs(factor) > 1e-10:
                    st.markdown(f"**Step {step}: R{j+1} → R{j+1} - ({factor:.4f})R{i+1}**")
                    A[j] = A[j] - factor * A[i]
                    st.write(A)
                    step += 1

        st.divider()
        st.subheader("Row Echelon Form:")
        st.write(A)

        rank_A = np.linalg.matrix_rank(A[:, :-1])
        rank_aug = np.linalg.matrix_rank(A)

        if rank_A == rank_aug == cols:
            st.success("System has a UNIQUE solution.")
            solution = np.linalg.solve(A[:rank_A, :-1], A[:rank_A, -1])
            st.success(f"Solution: {solution}")

        elif rank_A == rank_aug < cols:
            st.warning("System has INFINITE solutions.")

        else:
            st.error("System has NO solution (Inconsistent).")

def lagrange():
    num=st.number_input("Enter No.of data in table for each ➡️ X and Y:",value=1,min_value=1)
    dec=st.number_input("Enter No.of decimal points:",value=1,min_value=1,max_value=6)
    st.divider()
    X=[]
    Y=[]

    for i in range(num):
        x11=st.number_input(f"Enter X{i}👇",value=1.0,format=f"%.{dec}f")
        y11=st.number_input(f"Enter Y{i}👇",value=1.0,format=f"%.{dec}f")
        X.append(x11)
        Y.append(y11)
        st.divider()
    
    st.write(pd.DataFrame([X,Y],index=["X","Y"]))
    st.divider()
    inp=st.selectbox("Enter the Variable:",["X","Y"])

    try:
        if inp=="X":
            xx=st.number_input("Enter X value:")
            st.divider()
            if st.checkbox("VIEW ANSWER..."):
                val_tot=[]
                st.markdown(f"<big><b><u><big>:yellow[Step 1:]</big></u></b></big>",unsafe_allow_html=True)
                st.markdown(f"<b>Y({xx}) = </b>",unsafe_allow_html=True)

                numer_val=[]
                denom_val=[]

                numer_dig=[]
                denom_dig=[]

                for j in range(num):
                    val_num=1
                    val_den=1
                    numer=""
                    denom=""
                    t_numer=[]
                    t_denom=[]
                    for i in range(num):                        
                        if i!=j:
                            val_num*=(xx-X[i])
                            val_den*=(X[j]-X[i])
                            t_numer.append(round(xx-X[i],dec))
                            t_denom.append(round(X[j]-X[i],dec))
                            numer+=f"(({xx}-{X[i]})"
                            denom+=f"({X[j]}-{X[i]}))"
                    numer_dig.append(t_numer)
                    denom_dig.append(t_denom)
                    numer_val.append(val_num)
                    denom_val.append(val_den)
            
                    if j<num-1:
                        st.markdown(f"""<b><div style="display:inline-block; text-align: center; vertical-align: middle;">
                            <span style="display: block; border-bottom: 2px solid #fff; padding: 0 2px;">
                            <center>{numer}({Y[j]}) <big style='position:relative;left:10%;top:15px;font-size:25px;'> + </big> </center>
                            </span>
                            <span style="display: block; padding: 0 2px;">
                            <center>{denom}</center>
                            </span>
                            </div></b>""",unsafe_allow_html=True)
                    else:
                        st.markdown(f"""<b><div style="display:inline-block; text-align: center; vertical-align: middle;">
                            <span style="display: block; border-bottom: 2px solid #fff; padding: 0 2px;">
                            <center>{numer}({Y[j]})</center>
                            </span>
                            <span style="display: block; padding: 0 2px;">
                            <center>{denom}</center>
                            </span>
                            </div></b><br><br>""",unsafe_allow_html=True)
                    st.write("\n")
                    val_tot.append(round((val_num*Y[j])/val_den,dec))

                st.markdown(f"<big><b><u><big>:yellow[Step 2:]</big></u></b></big>",unsafe_allow_html=True)
                st.markdown(f"<b>Y({xx}) = </b>",unsafe_allow_html=True)

                for i in range(num):
                    if i<num-1:
                        ans_numer=""
                        ans_denom=""
                        for j in numer_dig[i]:
                            ans_numer+=f"({j})"
                        for k in denom_dig[i]:
                            ans_denom+=f"({k})"
                        ans_numer+=f"({Y[i]})"
                        st.markdown(f"""<b><div style="display:inline-block; text-align: center; vertical-align: middle;">
                            <span style="display: block; border-bottom: 2px solid #fff; padding: 0 2px;">
                            <center>({ans_numer}) <big style='position:relative;left:25px;top:18px;font-size:25px;'> + </big> </center>
                            </span>
                            <span style="display: block; padding: 0 2px;">
                            <center>{ans_denom}</center>
                            </span>
                            </div></b>""",unsafe_allow_html=True)
                    else:
                        ans_numer=""
                        ans_denom=""
                        for j in numer_dig[i]:
                            ans_numer+=f"({j})"
                        for k in denom_dig[i]:
                            ans_denom+=f"({k})"
                        ans_numer+=f"({Y[i]})"
                        st.markdown(f"""<b><div style="display:inline-block; text-align: center; vertical-align: middle;">
                            <span style="display: block; border-bottom: 2px solid #fff; padding: 0 2px;">
                            <center>({ans_numer}) <big style='position:relative;left:25px;top:18px;font-size:25px;'> </big> </center>
                            </span>
                            <span style="display: block; padding: 0 2px;">
                            <center>{ans_denom}</center>
                            </span>
                            </div><br><br></b>""",unsafe_allow_html=True)

                st.markdown(f"<big><b><u><big>:yellow[Step 3:]</big></u></b></big>",unsafe_allow_html=True)
                st.markdown(f"<b>Y({xx}) = </b>",unsafe_allow_html=True)
                for i in range(num):
                    if i<num-1:
                        st.markdown(f"""<b><div style="display:inline-block; text-align: center; vertical-align: middle;">
                            <span style="display: block; border-bottom: 2px solid #fff; padding: 0 2px;">
                            <center>({round(numer_val[i]*Y[i],dec)}) <big style='position:relative;left:25px;top:18px;font-size:25px;'> + </big> </center>
                            </span>
                            <span style="display: block; padding: 0 2px;">
                            <center>{round(denom_val[i],dec)}</center>
                            </span>
                            </div></b>""",unsafe_allow_html=True)
                    else:
                        st.markdown(f"""<b><div style="display:inline-block; text-align: center; vertical-align: middle;">
                            <span style="display: block; border-bottom: 2px solid #fff; padding: 0 2px;">
                            <center><big>({round(numer_val[i],dec)}) </big> </center>
                            </span>
                            <span style="display: block; padding: 0 2px;">
                            <center>{round(denom_val[i],dec)}</center>
                            </span>
                            </div><br><br></b>""",unsafe_allow_html=True)
                if 0 not in denom_val:    
                    lag_ans=""
                    k=1
                    for i in val_tot:
                        if k<len(val_tot):
                            lag_ans+=f"({round(i,dec)}) +"
                            k+=1
                        else:
                            lag_ans+=f"({round(i,dec)})"

                    st.markdown(f"<big><b><u><big>:yellow[Step 4:]</big></u></b></big>",unsafe_allow_html=True)
                    st.markdown(f"<b>Y({xx}) = {lag_ans}</b><br><br>",unsafe_allow_html=True)
                    st.markdown(f"<big><b><u><big>:yellow[Final Answer:]</big></u></b></big>",unsafe_allow_html=True)
                    st.write(f"Y({xx}) = {round(sum(val_tot),dec)}")
                    st.success(f"Thus, By Using Lagrange's Interpolation, we found that  Y({xx}) = {round(sum(val_tot),dec)}")
                else:
                    st.warning("Zero Division Error Occured")
                    st.warning(f"Please Check {denom_val.index(0)+1}th term denominator.....)")
    
        else:
            yy=st.number_input("Enter Y value:")
            st.divider()
        
            if st.checkbox("VIEW ANSWER..."):
                val_tot=[]
                st.markdown(f"<big><b><u><big>:yellow[Step 1:]</big></u></b></big>",unsafe_allow_html=True)
                st.markdown(f"<b>X({yy}) = </b>",unsafe_allow_html=True)

                numer_val=[]
                denom_val=[]

                numer_dig=[]
                denom_dig=[]
        
                for j in range(num):
                    val_num=1
                    val_den=1        
                    numer=""
                    denom=""
                    t_numer=[]
                    t_denom=[]
                    
                    for i in range(num):
                        if i!=j:
                            val_num*=(yy-Y[i])
                            val_den*=(Y[j]-Y[i])
                            t_numer.append(round(yy-Y[i],dec))
                            t_denom.append(round(Y[j]-Y[i],dec))
                            numer+=f"(({yy}-{Y[i]})"
                            denom+=f"({Y[j]}-{Y[i]}))"
                    numer_dig.append(t_numer)
                    denom_dig.append(t_denom)
                    numer_val.append(val_num)
                    denom_val.append(val_den)

                    if j<num-1:
                        st.markdown(f"""<b><div style="display:inline-block; text-align: center; vertical-align: middle;">
                            <span style="display: block; border-bottom: 2px solid #fff; padding: 0 2px;">
                            <center>{numer}({X[j]})  <big style='position:relative;left:10%;top:15px;font-size:25px;'> + </big> </center>
                            </span>
                            <span style="display: block; padding: 0 2px;">
                            <center>{denom}</center>
                            </span>
                            </div><br><br></b>""",unsafe_allow_html=True)
                    else:
                        st.markdown(f"""<b><div style="display:inline-block; text-align: center; vertical-align: middle;">
                            <span style="display: block; border-bottom: 2px solid #fff; padding: 0 2px;">
                            <center>{numer}({X[j]})</center>
                            </span>
                            <span style="display: block; padding: 0 2px;">
                            <center>{denom}</center>
                            </span>
                            </div></b><br><br>""",unsafe_allow_html=True)
                    st.write("\n")
                    val_tot.append(round((val_num*X[j])/val_den,dec))
                
                st.markdown(f"<big><b><u><big>:yellow[Step 2:]</big></u></b></big>",unsafe_allow_html=True)
                st.markdown(f"<b>X({yy}) = </b>",unsafe_allow_html=True)

                for i in range(num):
                    if i<num-1:
                        ans_numer=""
                        ans_denom=""
                        for j in numer_dig[i]:
                            ans_numer+=f"({j})"
                        for k in denom_dig[i]:
                            ans_denom+=f"({k})"
                        ans_numer+=f"({X[i]})"
                        st.markdown(f"""<b><div style="display:inline-block; text-align: center; vertical-align: middle;">
                            <span style="display: block; border-bottom: 2px solid #fff; padding: 0 2px;">
                            <center>({ans_numer}) <big style='position:relative;left:25px;top:18px;font-size:25px;'> + </big> </center>
                            </span>
                            <span style="display: block; padding: 0 2px;">
                            <center>{ans_denom}</center>
                            </span>
                            </div></b>""",unsafe_allow_html=True)
                    else:
                        ans_numer=""
                        ans_denom=""
                        for j in numer_dig[i]:
                            ans_numer+=f"({j})"
                        for k in denom_dig[i]:
                            ans_denom+=f"({k})"
                        ans_numer+=f"({X[i]})"
                        st.markdown(f"""<b><div style="display:inline-block; text-align: center; vertical-align: middle;">
                            <span style="display: block; border-bottom: 2px solid #fff; padding: 0 2px;">
                            <center>({ans_numer}) <big style='position:relative;left:25px;top:18px;font-size:25px;'> </big> </center>
                            </span>
                            <span style="display: block; padding: 0 2px;">
                            <center>{ans_denom}</center>
                            </span>
                            </div></b>""",unsafe_allow_html=True)

                st.markdown(f"<big><b><u><big>:yellow[Step 3:]</big></u></b></big>",unsafe_allow_html=True)
                st.markdown(f"<b>X({yy}) = </b>",unsafe_allow_html=True)

                for i in range(num):
                    if i<num-1:
                        st.markdown(f"""<b><div style="display:inline-block; text-align: center; vertical-align: middle;">
                            <span style="display: block; border-bottom: 2px solid #fff; padding: 0 2px;">
                            <center>({round(numer_val[i]*X[i],dec)}) <big style='position:relative;left:25px;top:18px;font-size:25px;'> + </big> </center>
                            </span>
                            <span style="display: block; padding: 0 2px;">
                            <center>{round(denom_val[i],dec)}</center>
                            </span>
                            </div></b>""",unsafe_allow_html=True)
                    else:
                        st.markdown(f"""<b><div style="display:inline-block; text-align: center; vertical-align: middle;">
                            <span style="display: block; border-bottom: 2px solid #fff; padding: 0 2px;">
                            <center><big>({round(numer_val[i],dec)}) </big> </center>
                            </span>
                            <span style="display: block; padding: 0 2px;">
                            <center>{round(denom_val[i],dec)}</center>
                            </span>
                            </div><br><br></b>""",unsafe_allow_html=True)
                if 0 not in denom_val:    
                    lag_ans=""
                    k=1
                    for i in val_tot:
                        if k<len(val_tot):
                            lag_ans+=f"({round(i,dec)}) +"
                            k+=1
                        else:
                            lag_ans+=f"({round(i,dec)})"

                    st.markdown(f"<big><b><u><big>:yellow[Step 4:]</big></u></b></big>",unsafe_allow_html=True)
                    st.markdown(f"<b>X({yy}) = {lag_ans}</b><br><br>",unsafe_allow_html=True)
                    st.markdown(f"<big><b><u><big>:yellow[Final Answer:]</big></u></b></big>",unsafe_allow_html=True)
                    st.write(f"X({yy}) = {round(sum(val_tot),dec)}")
                    st.success(f"Thus, By Using Lagrange's Interpolation, we found that  X({yy}) = {round(sum(val_tot),dec)}")
                else:
                    st.warning("Zero Division Error Occured")
                    st.warning(f"Please Check {denom_val.index(0)+1}th term denominator.....)")
    except ZeroDivisionError:
        st.warning("Zero Division Error Occurs...Please Recheck the previous process...")

def taylor_2():
    global num,term,X,Y,equ,x,y,h,dec
    ele=st.number_input("Enter the N'th element to be find",min_value=num+1,max_value=num+10)
    st.divider()

    if st.checkbox("VIEW ANSWER..."):
        f=sympy.simplify(equ)
        t=0
        for i in range(num,ele):
            ans=Y[t]
            derivatives=[f]

            for k in range(1, term):
                prev = derivatives[k-1]
                new_derivative = (sympy.diff(prev, x) +sympy.diff(prev, y) * f)
                derivatives.append(sympy.simplify(new_derivative))
            st.write(f"Ans:1={ans}+")
            for j in range(1,term):
                val = derivatives[j-1].subs({x: X[t],y: Y[t]})
                term_value = (h**j * val) / math.factorial(j)
                ans += term_value
                if j==term-1:
                    st.write(f"Ans:{j+1}={(((h**j)*(val))/math.factorial(j))}")
                else:
                    st.write(f"Ans:{j+1}={(((h**j)*(val))/math.factorial(j))}+")

            t+=1
            X.append(X[-1]+h)
            Y.append(ans)
            st.markdown(f"<mark>X<sub>{i}</sub> = {X[-1]} :: Y<sub>{i}</sub> = {Y[-1]}</mark>",unsafe_allow_html=True)
        st.table(pd.DataFrame(Y,index=X))

def taylor():
    global num,term,X,Y,equ,x,y,h,dec
    equ=st.text_input("Enter the equation dy/dx =")
    num=st.number_input("Enter No.of data in table for each ➡️ X and Y:",value=1,min_value=1)
    dec=st.number_input("Enter No.of decimal points:",value=2,min_value=2,max_value=5)
    term=st.number_input("Enter No.of terms:",value=3,min_value=3,max_value=6)
    
    st.divider()
    x=sympy.symbols('x')
    y=sympy.symbols('y')

    X=[]
    Y=[]

    for i in range(num):
        x11=st.number_input(f"Enter X{i}👇",value=1.0,format=f"%.{dec}f")
        y11=st.number_input(f"Enter Y{i}👇",value=1.0,format=f"%.{dec}f")
        X.append(x11)
        Y.append(y11)
        st.divider()

    if len(X)>2:
        h=X[1]-X[0]
        h_c=1
        for i in range(2,len(X)):
            if X[i]-X[i-1]==h:
                h_c+=1
        if h_c==len(X)-1:
            taylor_2()
    elif len(X)==1:
        h=st.number_input("Enter H value:",min_value=0.0)
        taylor_2() 
    else:
        st.warning("Give Equal interval values for X and check whether they are in ascending order...")

if a=="Lagrange Interpolation":
    if info=="Calculator":
        lagrange()
    elif info=="Introduction":
        st.markdown("<span style='font-size:30px;border:1px solid #fff;padding:10px 20px;color:lime;'>Lagrange Interpolation Formula</span>",text_alignment="center",unsafe_allow_html=True)
        st.markdown("<br>The link for Lagrange Interpolation has been given below...👇",unsafe_allow_html=True)
        st.link_button("Click Here:🔘",url="https://www.geeksforgeeks.org/maths/lagrange-interpolation-formula/")

elif a=="Gauss Elimination":
    if info=="Calculator":
        gauss()
    elif info=="Introduction":
        st.markdown("<span style='font-size:30px;border:1px solid #fff;padding:10px 20px;color:lime;'>Gaussian Elimination</span>",text_alignment="center",unsafe_allow_html=True)
        st.markdown("<br>The link for Gaussian Elimination has been given below...👇",unsafe_allow_html=True)
        st.link_button("Click Here:🔘",url="https://www.geeksforgeeks.org/maths/gauss-elimination-method/")  

else:
    if info=="Calculator":
        taylor()
    elif info=="Introduction":
        st.markdown("<span style='font-size:30px;border:1px solid #fff;padding:10px 20px;color:lime;'>Taylor's Series</span>",text_alignment="center",unsafe_allow_html=True)
        st.markdown("<br>The link for Taylor's Series has been given below...👇",unsafe_allow_html=True)
        st.link_button("Click Here:🔘",url="https://eee.poriyaan.in/topic/taylor-s-series-method-10671/#google_vignette")