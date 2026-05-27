# this script will average multiple sky files and subtract them from a source file
# 20 pixel sky files

import astrodata
import numpy as np
import matplotlib.pyplot as plt

# 20 pixel dark sky files

# output sky-subtracted files were made using these sky files * DO NOT MODIFY THE FOLLOWING 4 LINES *
sky9Boundaries = [80,89,110,119,170,179,200,209,390,399]
sky6Boundaries = [100,106,180,186,210,216,350,356,390,396]
sky15Boundaries = [80,95,110,125,200,215,285,300,390,405]
sky20Boundaries = [90,110,170,190,210,230,280,300,340,360]

boundaryList = sky20Boundaries

number = 5 # of sky files

# create a sum of all of the sky files
for num in range(len(boundaryList)):
	
	# initialize
	if num == 0:
	
		if boundaryList[num] < 100:
			extra1 = '00'
		else:
			extra1 = '0'
		
		if boundaryList[num+1] < 100:
			extra2 = '00'
		else:
			extra2 = '0'
	
		initial = 'S20250827S0050_noSkyCorrection_darkSky_' + extra1 + str(boundaryList[num]) + '-' + extra2 + str(boundaryList[num+1]) + '_1D.fits'
		initialAd = astrodata.open(initial)

		intensity = initialAd[0].data
		wavelength = initialAd[0].wcs(np.arange(intensity.size)).astype(np.float32)

	elif num % 2 == 0: # if the number is even and not if it was 0
		
		# in this case all the rest are 3 digits
		extra = '0' 
	
		sky = 'S20250827S0050_noSkyCorrection_darkSky_' + extra + str(boundaryList[num]) + '-' + extra + str(boundaryList[num+1]) + '_1D.fits'
		
		ad = astrodata.open(sky)
		
		intensity += ad[0].data
		wavelength += ad[0].data

# create averaged sky file		
avgIntensity = intensity/number
avgWavelength = wavelength

# open the science file
#source = 'S20250827S0050_stack_replicaTest_1D.fits'
source = 'S20250827S0050_noSkyCorrection_1595-1615_1D.fits'
sourceAd = astrodata.open(source)
sourceIntensity = sourceAd[0].data
sourceWave = sourceAd[0].wcs(np.arange(intensity.size)).astype(np.float32)

# create sky-subtracted science file
skySubtractedIntensity = sourceIntensity - avgIntensity


"""
# plot sky-subtracted science file
plt.xlabel(f'Wavelength [nm]')
plt.ylabel(f'Signal ({ad[0].hdr["BUNIT"]})')
plt.title('Manually subtracted 1595-1615 region')
plt.plot(sourceWave,skySubtractedIntensity,color='forestgreen',linewidth=0.8,label='Signal')
plt.xlim(525,767)
plt.ylim(-1.5e-18,)
plt.text(660,2e-18,r'H$\alpha$ 656.3 nm')
plt.text(556,6.3e-18,'[O I] 557.7 nm')
plt.text(640,0.7e-18,'[O I] 636.4 nm')
plt.text(633,-8e-19,'[O I] 630.0 nm')
plt.legend(fontsize=12)
plt.show()
"""
# zoom in on Halpha
"""
plt.xlabel(f'Wavelength [nm]')
plt.ylabel(f'Signal ({ad[0].hdr["BUNIT"]})')
plt.title(r'1595-1615 region zoomed in on H$\alpha$')
plt.plot(sourceWave,skySubtractedIntensity,color='forestgreen',linewidth=0.8,label='Signal')
plt.xlim(652,660)
plt.ylim(-2e-19,2.5e-18)
plt.text(656.6,1.8e-18,r'H$\alpha$ 656.3 nm')
plt.text(658,2.2e-19,'[N II] 658.3 nm')
plt.legend(fontsize=12)
plt.show()
"""
"""
skyfile = 'S20250827S0050_noSkyCorrection_darkSky_0340-0360_1D.fits'
ad = astrodata.open(skyfile)
intensity = ad[0].data
wavelength = ad[0].wcs(np.arange(intensity.size)).astype(np.float32)
#[90,110,170,190,210,230,280,300,340,360]

plt.xlabel(f'Wavelength [nm]')
plt.ylabel(f'Signal ({ad[0].hdr["BUNIT"]})')
plt.title('Dark sky region 0340-0360')
plt.plot(wavelength,intensity,color='dodgerblue',linewidth=0.8,label='Signal')
plt.legend(fontsize=12)
plt.show()

plt.xlabel(f'Wavelength [nm]')
plt.ylabel(f'Signal ({ad[0].hdr["BUNIT"]})')
plt.title('Non sky-subtracted 1209-1218 region with dark sky region')
plt.plot(sourceWave,sourceIntensity,color='dodgerblue',linewidth=0.8,label='Signal')
plt.legend(fontsize=12)
plt.show()
"""
"""
# output sky-subtracted science file
outname = 'TEST-S20250827S0050_manualSkyCorrection_1595-1615.fits'
#skySubtractedIntensity.write(outname) # an overwrite=True flag is possible

# create zero-array object
from astropy.io import fits

primary_hdu = fits.PrimaryHDU()

col_wave = fits.Column(name = 'wavelength', format='D', array = sourceWave)
col_flux = fits.Column(name = 'intensity', format='D', array = skySubtractedIntensity)

sci_hdu = fits.BinTableHDU.from_columns(
	[col_wave, col_flux],
	name = 'TEST1'
)

# HDU list
hdul = fits.HDUList([primary_hdu, sci_hdu])

# write to disk
hdul.writeto(outname)
"""
