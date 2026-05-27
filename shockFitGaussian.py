import math
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
import sky20AvgAndSubtract

# arrays that were previously being plotted by sky20AvgAndSubtract
int1595to1615 = sky20AvgAndSubtract.skySubtractedIntensity
wave1595to1615 = sky20AvgAndSubtract.sourceWave

xData = wave1595to1615
yData = int1595to1615

# I need to fit broad and narrow components at the same time which is fair
def gaussian1(x, amp1, mean1, sigma1):

	return amp1 * (np.exp(-((x - mean1) ** 2) / (2 * (sigma1 ** 2))))

def gaussian2(x, amp1, mean1, sigma1, amp2, mean2, sigma2):

	return amp1 * (np.exp(-((x - mean1) ** 2) / (2 * (sigma1 ** 2)))) + amp2 * (np.exp(-((x - mean2) ** 2) / (2 * (sigma2 ** 2))))
	
def gaussian3(x, amp1, mean1, sigma1, amp2, mean2, sigma2, amp3, mean3, sigma3):

	return amp1 * (np.exp(-((x - mean1) ** 2) / (2 * (sigma1 ** 2)))) + amp2 * (np.exp(-((x - mean2) ** 2) / (2 * (sigma2 ** 2)))) + amp3 * (np.exp(-((x - mean3) ** 2) / (2 * (sigma3 ** 2))))
	
def gaussian4(x, amp1, mean1, sigma1, amp2, mean2, sigma2, amp3, mean3, sigma3, amp4, mean4, sigma4):

	return amp1 * (np.exp(-((x - mean1) ** 2) / (2 * (sigma1 ** 2)))) + amp2 * (np.exp(-((x - mean2) ** 2) / (2 * (sigma2 ** 2)))) + amp3 * (np.exp(-((x - mean3) ** 2) / (2 * (sigma3 ** 2)))) + amp4 * (np.exp(-((x - mean4) ** 2) / (2 * (sigma4 ** 2))))

	#return (1/(sigma * math.sqrt(2*math.pi)) * np.exp(-((x - mean) ** 2) / (2 * (sigma ** 2)))) # from Taylor
	
def gaussianHe7072(x, ampHe, meanHe, sigmaHe):
	
	return ampHe * (np.exp(-((x - meanHe) ** 2) / (2 * (sigmaHe ** 2))))
	
# these work lets go!!
HaNarrow_guess = [2e-18,656.3,0.2] # amplitude, mean, sigma
HaBroad_guess = [3e-19, 656.3,0.8] # not perfect because the adjacent emission lines are skewing the Gaussian higher than it would be otherwise
He7072_guess = [0.7e-19,707.25,0.2]

Ha2_guess = [2e-18,656.3,0.2,3e-19,656.3,0.8] # narrow amp, mean, sigma, then broad
Ha3_guess = [2e-18,656.3,0.2,3e-19,656.3,0.8,2e-19,655.4,0.11]
Ha4_guess = [2e-18,656.3,0.2,3e-19,656.3,0.8,2e-19,655.4,0.11,1.2e-20,658.3,0.2]

initial_guess1 = HaBroad_guess
initial_guess2 = HaNarrow_guess

initial_3guess = Ha3_guess

initial_4guess = Ha4_guess

#narrowBounds = ([-np.inf,-np.inf,-np.inf],[np.inf,np.inf,np.inf])
#broadBounds = ([0,-np.inf,-np.inf],[5e-19,np.inf,np.inf])

# fit Gaussian with initial guess
#popt1, pcov1 = curve_fit(gaussian, xData, yData, p0=initial_guess1, bounds = broadBounds)
#popt2, pcov2 = curve_fit(gaussian, xData, yData, p0=initial_guess2, bounds = narrowBounds)

#popt, pcov = curve_fit(gaussian2, xData, yData, p0=initial_2guess)
#popt, pcov = curve_fit(gaussian3, xData, yData, p0=initial_3guess)
#poptHe, pcovHe = curve_fit(gaussianHe7072, xData, yData, p0=He7072_guess)

popt, pcov = curve_fit(gaussian4, xData, yData, p0=initial_4guess)
poptHe, pcovHe = curve_fit(gaussianHe7072, xData, yData, p0=He7072_guess)

diag = np.diag(pcov) # amp, mean, sigma, narrow, broad, 6554, 6583 
sqrtdiag = np.sqrt(diag)
#print("\n")
#print(diag)
#print("\n")
#print(sqrtdiag)

errNarrAmp = diag[0]
errNarrMean = diag[1]
errNarrSig = diag[2]
errBroAmp = diag[3]
errBroMean = diag[4]
errBroSig = diag[5]

errNarr = math.sqrt((errNarrAmp)**2 + (errNarrMean)**2 + (errNarrSig)**2)
errBro = math.sqrt((errBroAmp)**2 + (errBroMean)**2 + (errBroSig)**2)

narrInt = 5.2701E-19
broInt = 3.55238E-19

broToNarr = broInt/narrInt

errBroToNarr = broToNarr*(math.sqrt((errNarr/narrInt)**2+(errBro/broInt)))
#print("Error on broad to narrow ratio is {}".format(errBroToNarr))#
#
#print("Error on narrow component is {}".format(errNarr))
#print("Error on broad component is {}".format(errBro))

#print(*popt)

# recover fitted parameters
#amp_fit1, mean_fit1, sigma_fit1 = popt1
#amp_fit2, mean_fit2, sigma_fit2 = popt2

#amp_fit1, mean_fit1, sigma_fit1, amp_fit2, mean_fit2, sigma_fit2 = popt
#amp_fit1, mean_fit1, sigma_fit1, amp_fit2, mean_fit2, sigma_fit2, amp_fit3, mean_fit3, sigma_fit3 = popt
amp_fit1,mean_fit1,sigma_fit1,amp_fit2,mean_fit2,sigma_fit2,amp_fit3,mean_fit3,sigma_fit3,amp_fit4,mean_fit4,sigma_fit4=popt
amp_fitHe, mean_fitHe, sigma_fitHe = poptHe


gauss1 = amp_fit1 * (np.exp(-((xData - mean_fit1) ** 2) / (2 * (sigma_fit1 ** 2))))
gauss2 = amp_fit2 * (np.exp(-((xData - mean_fit2) ** 2) / (2 * (sigma_fit2 ** 2))))
gauss3 = amp_fit3 * (np.exp(-((xData - mean_fit3) ** 2) / (2 * (sigma_fit3 ** 2))))
gauss4 = amp_fit4 * (np.exp(-((xData - mean_fit4) ** 2) / (2 * (sigma_fit4 ** 2))))

totalGauss = gauss1 + gauss2 + gauss3 + gauss4

gaussHe = amp_fitHe * (np.exp(-((xData - mean_fitHe) ** 2) / (2 * (sigma_fitHe ** 2))))

"""
# plot file and fit
plt.xlabel(f'Wavelength [nm]')
plt.ylabel(f'Signal (W m-2 nm-1)')
plt.title('Ha fit 1595-1615 region')
plt.plot(xData,yData,color='forestgreen',linewidth=0.8,label='Signal')
plt.plot(xData,gaussian(xData,*popt1),color='cornflowerblue',linewidth=0.8,linestyle='--',label='Broad gaussian')
plt.plot(xData,gaussian(xData,*popt2),color='crimson',linewidth=0.8,linestyle='-.',label='Narrow gaussian')
#plt.xlim(525,767)
#plt.ylim(-1.5e-18,)
#plt.text(660,2e-18,r'H$\alpha$ 656.3 nm')
#plt.text(556,6.3e-18,'[O I] 557.7 nm')
#.text(640,0.7e-18,'[O I] 636.4 nm')
#plt.text(633,-8e-19,'[O I] 630.0 nm')
plt.legend(fontsize=12)
plt.show()

"""
"""
# calculate flux (integrate signal over wavelength)

def integrateGaussian1(x, amp1, mean1, sigma1):
	return amp1 * (np.exp(-((x - mean1) ** 2) / (2 * (sigma1 ** 2))))

from scipy.integrate import quad

#print("{}, {}, {}".format(amp_fit1,mean_fit1,sigma_fit1))

result, error = quad(integrateGaussian1, a=630, b=685, args=(amp_fit1,mean_fit1,sigma_fit1))

print("The result of the integral is {:.4g}".format(result))
print("The error of the integral is {:.4g}".format(error))
"""
#print("")
#print("Narrow. Amp: {}, mean: {}, sigma: {}".format(amp_fit1,mean_fit1,sigma_fit1))
#print("Broad. Amp: {}, mean: {}, sigma: {}".format(amp_fit2,mean_fit2,sigma_fit2))
#print("655.4. Amp: {}, mean: {}, sigma: {}".format(amp_fit3,mean_fit3,sigma_fit3))
#print("He I 7072. Amp: {}, mean: {}, sigma: {}".format(amp_fitHe,mean_fitHe,sigma_fitHe))

# broad and narrow simultaneously
plt.xlabel(f'Wavelength [nm]')
plt.ylabel(f'Signal (W m-2 nm-1)')
plt.title('Fit of H' + '\u03B1' + ' and surrounding emission lines')
plt.plot(xData,yData,color='lightpink',linewidth=1.3,label='Signal')
#plt.plot(xData,gaussian3(xData,*popt),color='blue',linewidth=0.8,linestyle='--',label='Total fit')
plt.plot(xData,totalGauss,color='darkred',linewidth=1,linestyle='--',label='Total fit')
plt.plot(xData,gauss1,color='royalblue',linewidth=1,linestyle='-.',label='Narrow. Amp: {:.4g}, mean: {:.6g}, sigma: {:.4g}'.format(amp_fit1,mean_fit1,sigma_fit1))
plt.plot(xData,gauss2,color='deepskyblue',linewidth=1,linestyle=':',label='Broad. Amp: {:.4g}, mean: {:.6g}, sigma: {:.4g}'.format(amp_fit2,mean_fit2,sigma_fit2))
plt.plot(xData,gauss3,color='forestgreen',linewidth=1,linestyle='-.',label='OH 655.4. Amp: {:.4g}, mean: {:.6g}, sigma: {:.4g}'.format(amp_fit3,mean_fit3,sigma_fit3))
plt.plot(xData,gauss4,color='rebeccapurple',linewidth=1,linestyle=':',label='[N II] 658.3. Amp: {:.4g}, mean: {:.6g}, sigma: {:.4g}'.format(amp_fit4,mean_fit4,abs(sigma_fit4)))
plt.plot(xData,gaussHe,color='deeppink',linewidth=1,linestyle='-.',label='He I 707.2. Amp: {:.4g}, mean: {:.6g}, sigma: {:.4g}'.format(amp_fitHe,mean_fitHe,sigma_fitHe))
plt.legend(fontsize=14)
plt.show()

# if it starts misbehaving
# find the values that surround the peak (e.g. 654-660)
"""
counter = 0
xMin = 652
xMax = 660

currentMin = 9999
currentMax = 9999

for value in xData:

	# calculate the difference between the desired coundary and the current value
	minNum = xMin - value
	maxNum = xMax - value
	
	# if this difference is smaller than the last one, replace it
	if 0 < minNum < currentMin:
		currentMin = minNum
		
	# if this difference is smaller than the last one, replace it
	if 0 < maxNum < currentMax:
		currentMax = maxNum
		
leftBound = xMin - currentMin
rightBound = xMax - currentMax

leftIndex = np.where(wave1595to1615==leftBound)[0][0]
rightIndex = np.where(wave1595to1615==rightBound)[0][0]

print(leftIndex)
print(rightIndex)

xDataB = wave1595to1615[leftIndex:rightIndex]
yDataB = int1595to1615[leftIndex:rightIndex]
"""
