plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

android {
    namespace = "com.aslamhossain.uastream"
    compileSdk = 34

    defaultConfig {
        applicationId = "com.aslamhossain.uastream"
        minSdk = 26
        targetSdk = 34
        versionCode = 1
        versionName = "1.0.0"
    }

    flavorDimensions += "form"
    productFlavors {
        create("mobile") {
            dimension = "form"
            applicationId = "com.aslamhossain.uastream"
        }
        create("tv") {
            dimension = "form"
            applicationId = "com.aslamhossain.uastream.tv"
        }
    }

    buildTypes {
        release {
            isMinifyEnabled = false
        }
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = "17"
    }
}
