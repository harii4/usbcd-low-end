package de.samuel.usbcd

import android.app.Activity
import android.os.Build

internal object Tab4StreamPolicy {
    fun isTarget(): Boolean = Build.MODEL == "SM-T530NU"

    fun start(activity: Activity, server: StreamServer) {
        // The Windows USB handoff can authenticate an open activity via onNewIntent.
        // Leave a cold USB launch idle until the user opens the tablet app.
        if (isTarget() && activity.intent?.component?.className == "de.samuel.usbcd.Connect") {
            activity.finish()
            return
        }
        server.start()
    }
}
