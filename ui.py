import pathlib
root = pathlib.Path('app_mojo/src/main')
assert (root / 'res/layout/fragment_launcher.xml').exists(), 'Upstream changed'
FILES = {}
FILES['res/layout/fragment_launcher.xml'] = r'''<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android" xmlns:app="http://schemas.android.com/apk/res-auto" android:id="@+id/fragment_menu_main" android:layout_width="match_parent" android:layout_height="match_parent"
 android:orientation="horizontal" android:padding="8dp" android:background="#050C17">
<ScrollView android:layout_width="0dp" android:layout_height="match_parent" android:layout_weight="3" android:background="@drawable/mp_panel">
<LinearLayout android:layout_width="match_parent" android:layout_height="wrap_content" android:orientation="vertical">
<com.kdt.mcgui.LauncherMenuButton android:id="@+id/news_button" style="@style/LauncherMenuButton.Universal"
 android:layout_width="match_parent" android:layout_height="@dimen/_42sdp" android:drawableStart="@drawable/ic_px_book"
 android:drawableTint="#3CF0B4" android:textColor="#EEF8F7" android:textAllCaps="false" android:text="@string/mcl_tab_wiki"/>
<com.kdt.mcgui.LauncherMenuButton android:id="@+id/social_media_button" style="@style/LauncherMenuButton.Universal"
 android:layout_width="match_parent" android:layout_height="@dimen/_42sdp" android:drawableStart="@drawable/ic_social_media"
 android:drawableTint="#3CF0B4" android:textColor="#EEF8F7" android:textAllCaps="false" android:text="@string/mcl_button_social_media"/>
<com.kdt.mcgui.LauncherMenuButton android:id="@+id/custom_control_button" style="@style/LauncherMenuButton.Universal"
 android:layout_width="match_parent" android:layout_height="@dimen/_42sdp" android:drawableStart="@drawable/ic_px_gamepad"
 android:drawableTint="#3CF0B4" android:textColor="#EEF8F7" android:textAllCaps="false" android:text="@string/mcl_option_customcontrol"/>
<com.kdt.mcgui.LauncherMenuButton android:id="@+id/install_jar_button" style="@style/LauncherMenuButton.Universal"
 android:layout_width="match_parent" android:layout_height="@dimen/_42sdp" android:drawableStart="@drawable/ic_px_java_run"
 android:drawableTint="#3CF0B4" android:textColor="#EEF8F7" android:textAllCaps="false" android:text="@string/main_install_jar_file"/>
<com.kdt.mcgui.LauncherMenuButton android:id="@+id/open_files_button" style="@style/LauncherMenuButton.Universal"
 android:layout_width="match_parent" android:layout_height="@dimen/_42sdp" android:drawableStart="@drawable/ic_px_folder"
 android:drawableTint="#3CF0B4" android:textColor="#EEF8F7" android:textAllCaps="false" android:text="@string/mcl_button_open_directory"/>
<com.kdt.mcgui.LauncherMenuButton android:id="@+id/share_logs_button" style="@style/LauncherMenuButton.Universal"
 android:layout_width="match_parent" android:layout_height="@dimen/_42sdp" android:drawableStart="@drawable/ic_px_sharelog"
 android:drawableTint="#3CF0B4" android:textColor="#EEF8F7" android:textAllCaps="false" android:text="@string/main_share_logs"/>
</LinearLayout></ScrollView>
<LinearLayout android:layout_width="0dp" android:layout_height="match_parent" android:layout_weight="7" android:layout_marginStart="8dp" android:orientation="vertical">
<FrameLayout android:layout_width="match_parent" android:layout_height="0dp" android:layout_weight="1" android:background="@drawable/mp_panel" android:clipToOutline="true">
<ImageView android:layout_width="match_parent" android:layout_height="match_parent" android:scaleType="centerCrop" android:src="@drawable/mp_scene" android:importantForAccessibility="no"/>
<View android:layout_width="match_parent" android:layout_height="match_parent" android:background="@drawable/mp_shade"/>
<TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_gravity="center_vertical" android:layout_marginStart="18dp"
 android:text="Jump back into\nyour world." android:textColor="#FFFFFF" android:textStyle="bold" android:textSize="@dimen/_18ssp"/>
</FrameLayout>
<LinearLayout android:layout_width="match_parent" android:layout_height="@dimen/_44sdp" android:layout_marginTop="8dp" android:orientation="horizontal">
<com.kdt.mcgui.mcVersionSpinner android:id="@+id/mc_version_spinner" android:layout_width="0dp" android:layout_height="match_parent" android:layout_weight="1"
 android:background="@drawable/mp_panel" android:drawableEnd="@drawable/spinner_arrow" app:drawableEndPadding="@dimen/_1sdp" app:drawableEndSize="@dimen/_12sdp"
 app:drawableStartIntegerScaling="true" app:drawableStartSize="@dimen/_36sdp"/>
<ImageButton android:id="@+id/edit_profile_button" android:layout_width="@dimen/_40sdp" android:layout_height="match_parent" android:layout_marginStart="8dp"
 android:background="@drawable/mp_panel" android:src="@drawable/ic_px_edit" android:contentDescription="@null"/>
<androidx.appcompat.widget.AppCompatButton android:id="@+id/play_button" android:layout_width="@dimen/_110sdp" android:layout_height="match_parent" android:layout_marginStart="8dp"
 android:background="@drawable/mp_play" android:text="@string/main_play" android:textColor="#03241A" android:textStyle="bold" android:textSize="@dimen/_13ssp"/>
</LinearLayout></LinearLayout></LinearLayout>
'''
FILES['res/layout-land/fragment_launcher.xml'] = r'''<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android" xmlns:app="http://schemas.android.com/apk/res-auto" android:id="@+id/fragment_menu_main" android:layout_width="match_parent" android:layout_height="match_parent"
 android:orientation="horizontal" android:padding="8dp" android:background="#050C17">
<ScrollView android:layout_width="0dp" android:layout_height="match_parent" android:layout_weight="3" android:background="@drawable/mp_panel">
<LinearLayout android:layout_width="match_parent" android:layout_height="wrap_content" android:orientation="vertical">
<com.kdt.mcgui.LauncherMenuButton android:id="@+id/news_button" style="@style/LauncherMenuButton.Universal"
 android:layout_width="match_parent" android:layout_height="@dimen/_42sdp" android:drawableStart="@drawable/ic_px_book"
 android:drawableTint="#3CF0B4" android:textColor="#EEF8F7" android:textAllCaps="false" android:text="@string/mcl_tab_wiki"/>
<com.kdt.mcgui.LauncherMenuButton android:id="@+id/social_media_button" style="@style/LauncherMenuButton.Universal"
 android:layout_width="match_parent" android:layout_height="@dimen/_42sdp" android:drawableStart="@drawable/ic_social_media"
 android:drawableTint="#3CF0B4" android:textColor="#EEF8F7" android:textAllCaps="false" android:text="@string/mcl_button_social_media"/>
<com.kdt.mcgui.LauncherMenuButton android:id="@+id/custom_control_button" style="@style/LauncherMenuButton.Universal"
 android:layout_width="match_parent" android:layout_height="@dimen/_42sdp" android:drawableStart="@drawable/ic_px_gamepad"
 android:drawableTint="#3CF0B4" android:textColor="#EEF8F7" android:textAllCaps="false" android:text="@string/mcl_option_customcontrol"/>
<com.kdt.mcgui.LauncherMenuButton android:id="@+id/install_jar_button" style="@style/LauncherMenuButton.Universal"
 android:layout_width="match_parent" android:layout_height="@dimen/_42sdp" android:drawableStart="@drawable/ic_px_java_run"
 android:drawableTint="#3CF0B4" android:textColor="#EEF8F7" android:textAllCaps="false" android:text="@string/main_install_jar_file"/>
<com.kdt.mcgui.LauncherMenuButton android:id="@+id/open_files_button" style="@style/LauncherMenuButton.Universal"
 android:layout_width="match_parent" android:layout_height="@dimen/_42sdp" android:drawableStart="@drawable/ic_px_folder"
 android:drawableTint="#3CF0B4" android:textColor="#EEF8F7" android:textAllCaps="false" android:text="@string/mcl_button_open_directory"/>
<com.kdt.mcgui.LauncherMenuButton android:id="@+id/share_logs_button" style="@style/LauncherMenuButton.Universal"
 android:layout_width="match_parent" android:layout_height="@dimen/_42sdp" android:drawableStart="@drawable/ic_px_sharelog"
 android:drawableTint="#3CF0B4" android:textColor="#EEF8F7" android:textAllCaps="false" android:text="@string/main_share_logs"/>
</LinearLayout></ScrollView>
<LinearLayout android:layout_width="0dp" android:layout_height="match_parent" android:layout_weight="7" android:layout_marginStart="8dp" android:orientation="vertical">
<FrameLayout android:layout_width="match_parent" android:layout_height="0dp" android:layout_weight="1" android:background="@drawable/mp_panel" android:clipToOutline="true">
<ImageView android:layout_width="match_parent" android:layout_height="match_parent" android:scaleType="centerCrop" android:src="@drawable/mp_scene" android:importantForAccessibility="no"/>
<View android:layout_width="match_parent" android:layout_height="match_parent" android:background="@drawable/mp_shade"/>
<TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_gravity="center_vertical" android:layout_marginStart="18dp"
 android:text="Jump back into\nyour world." android:textColor="#FFFFFF" android:textStyle="bold" android:textSize="@dimen/_18ssp"/>
</FrameLayout>
<LinearLayout android:layout_width="match_parent" android:layout_height="@dimen/_44sdp" android:layout_marginTop="8dp" android:orientation="horizontal">
<com.kdt.mcgui.mcVersionSpinner android:id="@+id/mc_version_spinner" android:layout_width="0dp" android:layout_height="match_parent" android:layout_weight="1"
 android:background="@drawable/mp_panel" android:drawableEnd="@drawable/spinner_arrow" app:drawableEndPadding="@dimen/_1sdp" app:drawableEndSize="@dimen/_12sdp"
 app:drawableStartIntegerScaling="true" app:drawableStartSize="@dimen/_36sdp"/>
<ImageButton android:id="@+id/edit_profile_button" android:layout_width="@dimen/_40sdp" android:layout_height="match_parent" android:layout_marginStart="8dp"
 android:background="@drawable/mp_panel" android:src="@drawable/ic_px_edit" android:contentDescription="@null"/>
<androidx.appcompat.widget.AppCompatButton android:id="@+id/play_button" android:layout_width="@dimen/_110sdp" android:layout_height="match_parent" android:layout_marginStart="8dp"
 android:background="@drawable/mp_play" android:text="@string/main_play" android:textColor="#03241A" android:textStyle="bold" android:textSize="@dimen/_13ssp"/>
</LinearLayout></LinearLayout></LinearLayout>
'''
FILES['res/drawable/mp_panel.xml'] = r'''<shape xmlns:android="http://schemas.android.com/apk/res/android"><solid android:color="#0C1A2A"/><stroke android:width="1dp" android:color="#1D4A52"/><corners android:radius="14dp"/></shape>
'''
FILES['res/drawable/mp_play.xml'] = r'''<shape xmlns:android="http://schemas.android.com/apk/res/android"><gradient android:startColor="#7DFFD0" android:endColor="#14C795"/><corners android:radius="14dp"/></shape>
'''
FILES['res/drawable/mp_shade.xml'] = r'''<shape xmlns:android="http://schemas.android.com/apk/res/android"><gradient android:startColor="#E6040A16" android:endColor="#00040A16"/></shape>
'''
for path, text in FILES.items():
    p = root / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
scene = root / 'res/drawable-nodpi/mp_scene.jpg'
scene.parent.mkdir(parents=True, exist_ok=True)
src = pathlib.Path('mp_scene.jpg')
assert src.exists(), 'mp_scene.jpg upload kora nei (repo root e din)'
scene.write_bytes(src.read_bytes())
print('home screen patched')
