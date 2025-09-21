# 📱 Mobile App Setup - Complete Guide

## 🚀 **Quick Start (Recommended)**

### **Option 1: Use the Batch Script (Windows)**
```bash
# Double-click this file or run in Command Prompt:
start_mobile_app.bat
```

### **Option 2: Use the PowerShell Script (Windows)**
```powershell
# Run in PowerShell:
.\start_mobile_app.ps1
```

### **Option 3: Manual Setup**

#### **Step 1: Start the Backend**
```bash
cd "project-bolt-sb1-1kdw7ggl/backend"
python persistent_backend.py
```

#### **Step 2: Start the Mobile App**
```bash
cd "project-bolt-sb1-1kdw7ggl/project"
npm run dev
```

## 📱 **How to Run on Mobile**

### **1. Install Expo Go App**
- **Android**: Download from Google Play Store
- **iOS**: Download from App Store

### **2. Scan QR Code**
- When you run `npm run dev`, a QR code will appear in the terminal
- Open Expo Go app on your phone
- Scan the QR code with your phone's camera or Expo Go app

### **3. Alternative Connection Methods**
- **Tunnel**: Use `npx expo start --tunnel` for external access
- **LAN**: Use `npx expo start --lan` for local network access
- **Local**: Use `npx expo start --localhost` for localhost only

## 🔧 **Troubleshooting**

### **If Backend is Not Running:**
```bash
# Check if backend is running
curl http://localhost:8001/health

# If not running, start it:
cd "project-bolt-sb1-1kdw7ggl/backend"
python persistent_backend.py
```

### **If Mobile App Won't Start:**
```bash
# Install dependencies
cd "project-bolt-sb1-1kdw7ggl/project"
npm install

# Clear cache and restart
npx expo start --clear

# Or try with tunnel
npx expo start --tunnel
```

### **If QR Code Doesn't Work:**
```bash
# Try different connection methods
npx expo start --tunnel
npx expo start --lan
npx expo start --localhost
```

### **If App Crashes on Mobile:**
1. **Check Backend**: Ensure backend is running on port 8001
2. **Check Network**: Ensure phone and computer are on same network
3. **Clear Cache**: Use `npx expo start --clear`
4. **Restart**: Close Expo Go app and scan QR code again

## 📊 **System Status Check**

### **Backend Status:**
- **URL**: http://localhost:8001
- **Health Check**: http://localhost:8001/health
- **API Docs**: http://localhost:8001/docs

### **Mobile App Status:**
- **QR Code**: Should appear in terminal after running `npm run dev`
- **Expo Go**: Should connect and load the app
- **Network**: Should show "Connected" status

## 🎯 **Expected Behavior**

### **When Everything Works:**
1. **Backend**: Shows "Backend running on port 8001" message
2. **Mobile App**: Shows QR code in terminal
3. **Expo Go**: Connects and loads the app
4. **App**: Shows login screen with no mock data

### **App Features (No Mock Data):**
- ✅ **Login/Register**: Real user authentication
- ✅ **Issue Reporting**: Real issues with ML classification
- ✅ **Leaderboards**: Empty initially, populated by real users
- ✅ **Reports**: Empty initially, populated by real users
- ✅ **Tasks**: Empty initially, populated by real users
- ✅ **Dashboards**: Real-time data from backend

## 🚨 **Common Issues & Solutions**

### **Issue: "Network request failed"**
**Solution**: 
1. Ensure backend is running on port 8001
2. Check if phone and computer are on same network
3. Try using tunnel: `npx expo start --tunnel`

### **Issue: "Cannot find module"**
**Solution**:
```bash
cd "project-bolt-sb1-1kdw7ggl/project"
npm install
npx expo start --clear
```

### **Issue: "Expo Go not connecting"**
**Solution**:
1. Update Expo Go app to latest version
2. Clear Expo Go app cache
3. Try different connection method (tunnel/lan/localhost)

### **Issue: "Backend not responding"**
**Solution**:
```bash
cd "project-bolt-sb1-1kdw7ggl/backend"
pip install PyJWT fastapi uvicorn pydantic[email] python-multipart email-validator
python persistent_backend.py
```

## 📱 **Mobile App Testing**

### **Test User Registration:**
1. Open app on mobile
2. Tap "Sign Up"
3. Enter real user details
4. Verify registration works

### **Test Issue Reporting:**
1. Login with registered user
2. Tap "Report Issue"
3. Enter issue details
4. Verify ML classification works

### **Test Data Persistence:**
1. Report an issue
2. Restart the app
3. Verify issue still exists
4. Check "My Reports" section

## 🎉 **Success Indicators**

### **Backend Running:**
```
🚀 Starting Persistent ML Backend...
📡 Backend URL: http://localhost:8001
📚 API Documentation: http://localhost:8001/docs
🔍 Health Check: http://localhost:8001/health
🤖 ML Classification: Active with Advanced Algorithm
💾 Data Persistence: ENABLED - All data saved permanently
🚫 Mock Data: REMOVED - Only real user data
📱 Ready for mobile app connection!
```

### **Mobile App Running:**
```
› Metro waiting on exp://192.168.1.100:8081
› Scan the QR code above with Expo Go (Android) or the Camera app (iOS)
```

### **App Working:**
- ✅ Login screen appears
- ✅ No mock data visible
- ✅ User registration works
- ✅ Issue reporting works
- ✅ ML classification works
- ✅ Data persists between sessions

## 🚀 **Ready to Use!**

Your mobile app is now ready with:
- ✅ **No Mock Data**: All predefined data removed
- ✅ **Real Backend**: Persistent data storage
- ✅ **ML Integration**: Working on real user data
- ✅ **Mobile Ready**: Works on Android and iOS
- ✅ **Production Ready**: Uses only real user data

**🎯 Start the app and begin building your community-driven civic issue reporting system!**
