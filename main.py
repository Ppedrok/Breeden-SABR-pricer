import numpy as np
import scipy.stats as st
import matplotlib.pyplot as plt
from scipy.integrate import trapezoid

def implied_vol(K, T, f, alpha, beta, rho, gamma):
    K = np.array(K).flatten()
    # Evitiamo divisioni per zero se K == f
    z = (gamma / alpha) * ((f * K)**((1.0 - beta) / 2.0)) * np.log(f / K)
    
    # x(z) con protezione per Rho e logaritmi
    # Usiamo nan_to_num per gestire i casi limite
    temp = np.sqrt(1.0 - 2.0 * rho * z + z**2) + z - rho
    x_z = np.log(temp / (1.0 - rho))
    
    # Se z è quasi 0 (ATM), z/x_z tende a 1
    z_over_xz = np.where(np.abs(z) < 1e-7, 1.0, z / x_z)
    
    A = alpha / ((f * K)**((1.0 - beta) / 2.0) * (
        1.0 + ((1.0 - beta)**2 / 24.0) * (np.log(f / K)**2) +
        ((1.0 - beta)**4 / 1920.0) * (np.log(f / K)**4)
    ))
    
    B = 1.0 + (
        ((1.0 - beta)**2 / 24.0) * (alpha**2 / (f * K)**(1.0 - beta)) +
        (0.25 * rho * beta * gamma * alpha) / ((f * K)**((1.0 - beta) / 2.0)) +
        ((2.0 - 3.0 * rho**2) / 24.0) * gamma**2
    ) * T

    return A * z_over_xz * B

def BS_Call_Option_Price(CP,S_0,K,sigma,tau,r):

    d1    = (np.log(S_0 / K) + (r + 0.5 * np.power(sigma,2.0)) 
        * tau) / (sigma * np.sqrt(tau))
    d2    = d1 - sigma * np.sqrt(tau)
    if str(CP).lower()=="c" or str(CP).lower()=="1":
        value = st.norm.cdf(d1) * S_0 - st.norm.cdf(d2) * K * np.exp(-r * tau)
    elif str(CP).lower()=="p" or str(CP).lower()=="-1":
        value = st.norm.cdf(-d2) * K * np.exp(-r * tau) - st.norm.cdf(-d1)*S_0
    return value

def dV2dK2(V,K,bump): 
    over=V(K+bump)
    mid=V(K)
    under=V(K- bump)
    value= (over - 2 * mid + under) / ( bump ** 2)
    return value

def payoff_a(x):
    return np.maximum(x**2-1.2*x,0)

def payoff_b(x):
    return np.maximum(x-1.5,0)

def payoff_c(x):
    return np.maximum(1.7-x,0)+np.maximum(x-1.4,0)
def payoff_d(x):
    return np.maximum(4-x**3,0)+np.maximum(x-2,0)

def formula_finale(iv_puts,iv_calls,k_puts,k_calls,payoff,S_0,T,r,bump):
    base_term=payoff(S_0)
    integrand_puts=[]
    for i,j in zip(iv_puts,k_puts):
        price=BS_Call_Option_Price('p',S_0,j,i,T,r)
        deriv2=dV2dK2(payoff,j,bump)
        integrand_puts.append(price*deriv2)
    integral_puts=np.trapezoid(integrand_puts,k_puts)
    integrand_calls=[]

    for z,h in zip(iv_calls,k_calls):
        price=BS_Call_Option_Price('c',S_0,h,z,T,r)
        deriv2=dV2dK2(payoff,h,bump)
        integrand_calls.append(price*deriv2)
    integral_calls=np.trapezoid(integrand_calls,k_calls)

    value= base_term+integral_puts+integral_calls
    return value
    



