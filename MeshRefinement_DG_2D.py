#!/usr/bin/env python3

import numpy as np
import matplotlib.pyplot as plt

alpha1 = 0.3

class Draw:

    def __init__( self, N, nX_C, nX_F, PlotGhostData ):

        self.N    = N
        self.nX_C = nX_C
        self.nX_F = nX_F
        self.PlotGhostData = PlotGhostData

        self.xL_C = np.array( [ 0.1, 0.1 ], np.float64 )
        self.dX_C = np.array( [ 0.8, 0.8 ], np.float64 )
        self.xL_F = np.array( [ 0.5, 0.5 ], np.float64 )
        self.dX_F = np.float64( self.nX_F / self.nX_C )
        self.xL_I = self.xL_C + [ -0.05, 0.01 ]
        self.dX_I = np.array( [ 0.5, 0.25 ], np.float64 )

        return


    def GetQuadrature( self ):

        if self.N == 1:

            wq = np.array( [ +1.0 ], np.float64 )
            xq = np.array( [ +0.0 ], np.float64 )

        elif self.N == 2:

            wq = np.array( [ +1.0, +1.0 ], np.float64 ) / 2.0
            xq = np.array( [ -1.0, +1.0 ], np.float64 ) / np.sqrt( 12.0 )

        elif self.N == 3:

            wq = np.array( [ +5.0, +8.0, +5.0 ], np.float64 ) / 18.0
            xq = np.array( [ -1.0, +0.0, +1.0 ], np.float64 ) \
                   * np.sqrt( 3.0 / 20.0 )

        else:

          print( 'Invalid choice of N: {:}'.format( self.N ) )
          exit( 'Exiting...' )

        self.wq = wq
        self.xq = xq

        return


    def CreateGrids( self, fig ):

        self.axC = fig.add_axes( [self.xL_C[0],self.xL_C[1], \
                                  self.dX_C[0],self.dX_C[1]] )
        self.axC.xaxis.set_visible( False )
        self.axC.yaxis.set_visible( False )

        dX = 1.0 / np.float64( self.nX_C )
        for iX1 in range( self.nX_C[0] ):
            self.axC.axvline( dX[0]*iX1, c = 'k' )
        for iX2 in range( self.nX_C[1] ):
            self.axC.axhline( dX[1]*iX2, c = 'k' )

        self.axF = self.axC.inset_axes( [self.xL_F[0],self.xL_F[1], \
                                         self.dX_F[0],self.dX_F[1]] )
        self.axF.xaxis.set_visible( False )
        self.axF.yaxis.set_visible( False )

        nX = 2 * self.nX_F
        dX = 1.0 / np.float64( nX )
        self.axF.axvline( 0, c = 'b' )

        for iX1 in range( nX[0] ):
            self.axF.axvline( dX[0]*iX1, c = 'b' )
        for iX2 in range( nX[1] ):
            self.axF.axhline( dX[1]*iX2, c = 'b' )

        for axis in ['top','bottom','left','right']:
            self.axF.spines[axis].set_linewidth( 3 )
            self.axF.spines[axis].set_color( 'b' )
            self.axF.spines[axis].set_zorder( 0 )

        self.axF.set_xlim( 0.0, 1.0 )
        self.axF.set_ylim( 0.0, 1.0 )

        self.axC.set_xlim( 0.0, 1.0 )
        self.axC.set_ylim( 0.0, 1.0 )

        self.axC.set_aspect( 'equal' )
        self.axF.set_aspect( 'equal' )

        self.axC.text( 0.5, -0.05, 'x', fontsize = 18 )
        self.axC.text( -0.05, 0.5, 'y', fontsize = 18 )

        return


    def AddInset( self ):

        self.axI = self.axC.inset_axes( [self.xL_I[0],self.xL_I[1], \
                                         self.dX_I[0],self.dX_I[1]] )
        self.axI.xaxis.set_visible( False )
        self.axI.yaxis.set_visible( False )

        self.axI.axvline( 0.5, c = 'k' )

        # Gridlines for fine cell in coarse cell
        self.axI.plot( [ 0.00, 0.50 ], [ 0.50, 0.50 ], 'b-', alpha = alpha1 )
        self.axI.plot( [ 0.25, 0.25 ], [ 0.00, 1.00 ], 'b-', alpha = alpha1 )

        if self.PlotGhostData:
            self.axI.plot( [ 0.50, 1.00 ], [ 0.50, 0.50 ], 'b-' )
            self.axI.plot( [ 0.75, 0.75 ], [ 0.00, 1.00 ], 'b-' )

        for axis in ['top','bottom','left','right']:
            self.axI.spines[axis].set_linewidth( 3 )
            self.axI.spines[axis].set_color( 'k' )
            self.axI.spines[axis].set_zorder( 0 )

        self.axI.set_xlim( 0.0, 1.0 )
        self.axI.set_ylim( 0.0, 1.0 )

        dX_C = 1.0 / np.float64( self.nX_C )
        dX_F = 1.0 / np.float64( 2 * self.nX_F )

        alpha = 0.4

        # Top-left

        self.axC.plot( [ self.xL_I[0], \
                         self.xL_F[0] - dX_C[0] ], \
                       [ self.xL_I[1] + self.dX_I[1], \
                         self.xL_F[1] + self.dX_F[1] - dX_C[1] ], 'k-' )

        # Bottom-right

        self.axC.plot( [ self.xL_I[0] + self.dX_I[0], \
                         self.xL_F[0] + dX_C[0] ], \
                       [ self.xL_I[1], \
                         self.xL_F[1] + self.dX_F[1] - 2 * dX_C[1] ], 'k-' )

        self.axF.plot( [ 1.72 * dX_F[0], \
                         2 * dX_F[0] ], \
                       [ 0.0, \
                         2 * dX_F[1] ], 'k-' )

#        # Top-right
#
#        self.axC.plot( [ self.xL_I[0] + self.dX_I[0], \
#                         self.xL_F[0] + dX_C[0] ], \
#                       [ self.xL_I[1] + self.dX_I[1], \
#                         self.xL_F[1] + 2 * dX_C[1] ], 'k-' )
#
#        self.axF.plot( [ 1.25 * dX_F[0], \
#                         2 * dX_F[0] ], \
#                       [ 0.0, \
#                         4 * dX_F[1] ], 'k-' )
#
#        # Bottom-left
#
#        self.axC.plot( [ self.xL_I[0], \
#                         self.xL_F[0] - dX_C[0] ], \
#                       [ self.xL_I[1], \
#                         self.xL_F[1] + self.dX_F[1] - 2 * dX_C[1] ], 'k-' )
#
#        self.axI.plot( [ 0.0, \
#                         2 * dX_F[0] ], \
#                       [ 0.0, \
#                         4.2*self.dX_I[1] ], 'k--', alpha = alpha )

        return


    def AddQuadraturePoints( self ):

        # Points in coarse element

        dx = 1.0 / np.float64( self.nX_C )
        xC = 3.5 * dx[0]
        yC = 5.5 * dx[1]
        xqX = xC + dx[0] * self.xq
        xqY = yC + dx[1] * self.xq
        for i in range( self.N ):
            for j in range( self.N ):
                self.axC.plot( xqX[i], xqY[j], 'k.' )

        xqX = ( 2.0 * self.xq + 1.0 ) / 4.0
        xqY = ( 2.0 * self.xq + 1.0 ) / 2.0
        for i in range( self.N ):
            for j in range( self.N ):
                self.axI.plot( xqX[i], xqY[j], 'k.' )
                if self.PlotGhostData:
                    self.axI.plot( xqX[i] + self.dX_I[0], xqY[j], \
                                   'k.', alpha = alpha1 )

        for i in range( xqY.shape[0] ):
            self.axI.plot( 0.5, xqY[i], 'ks' )

        # Points in fine elements

        dx = 1.0 / ( 2.0 * np.float64( self.nX_F ) )

        for xC, yC in [ [0.5 * dx[0], 2.5 * dx[1]], \
                        [0.5 * dx[0], 3.5 * dx[1]], \
                        [1.5 * dx[0], 2.5 * dx[1]], \
                        [1.5 * dx[0], 3.5 * dx[1]] ]:
            xqX = xC + dx[0] * self.xq
            xqY = yC + dx[1] * self.xq
            for i in range( self.N ):
                for j in range( self.N ):
                    self.axF.plot( xqX[i], xqY[j], 'b.', transform = self.axF.transAxes )

        xqX = ( 2.0 * self.xq + 1.0 ) / 8.0 + self.dX_I[0]
        xqY = ( 2.0 * self.xq + 1.0 ) / 4.0
        for i in range( self.N ):
            for j in range( self.N ):
                self.axI.plot( xqX[i], xqY[j], 'b.' )
                if self.PlotGhostData:
                    self.axI.plot( xqX[i] - self.dX_I[0], xqY[j], \
                                   'b.', alpha = alpha1 )

        for i in range( xqY.shape[0] ):
            self.axI.plot( 0.5, xqY[i], 'bs' )

        xqX = ( 2.0 * self.xq + 1.0 ) / 8.0 + self.dX_I[0]
        xqY = ( 2.0 * self.xq + 1.0 ) / 4.0 + self.dX_I[0]
        for i in range( self.N ):
            for j in range( self.N ):
                self.axI.plot( xqX[i], xqY[j], 'b.' )
                if self.PlotGhostData:
                    self.axI.plot( xqX[i] - self.dX_I[0], xqY[j], \
                                   'b.', alpha = alpha1 )

        for i in range( xqY.shape[0] ):
            self.axI.plot( 0.5, xqY[i], 'bs' )

        xqX = ( 2.0 * self.xq + 1.0 ) / 8.0 + 1.5 * self.dX_I[0]
        xqY = ( 2.0 * self.xq + 1.0 ) / 4.0
        for i in range( self.N ):
            for j in range( self.N ):
                self.axI.plot( xqX[i] - self.dX_I[0], xqY[j], \
                               'b.', alpha = alpha1 )
                if self.PlotGhostData:
                    self.axI.plot( xqX[i], xqY[j], 'b.' )

        xqX = ( 2.0 * self.xq + 1.0 ) / 8.0 + 1.5 * self.dX_I[0]
        xqY = ( 2.0 * self.xq + 1.0 ) / 4.0 + self.dX_I[0]
        for i in range( self.N ):
            for j in range( self.N ):
                self.axI.plot( xqX[i] - self.dX_I[0], xqY[j], \
                               'b.', alpha = alpha1 )
                if self.PlotGhostData:
                    self.axI.plot( xqX[i], xqY[j], 'b.' )

        return


if __name__ == '__main__':

    N    = 2
    nX_C = np.array( [ 8, 8 ], np.int64 )
    nX_F = np.array( [ 3, 3 ], np.int64 )
    PlotGhostData = True

    D = Draw( N, nX_C, nX_F, PlotGhostData )

    D.GetQuadrature()

    fig = plt.figure( figsize = (8,8) )
    D.CreateGrids( fig )
    D.AddInset()
    D.AddQuadraturePoints()

    plt.savefig( 'fig.dg_{:d}.pdf'.format(N), dpi = 300 )
#    plt.show()
    plt.close()
