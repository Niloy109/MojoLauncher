import pathlib, re, shutil
root = pathlib.Path('app_mojo/src/main')
assert (root/'res/layout/fragment_launcher.xml').exists(), 'Upstream changed'
NS = 'xmlns:android="http://schemas.android.com/apk/res/android" xmlns:app="http://schemas.android.com/apk/res-auto"'
def write(path, text):
    p = root/path; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text)

def item(i, icon, text, extra=''):
    return f'''<com.kdt.mcgui.LauncherMenuButton android:id="@+id/{i}" style="@style/LauncherMenuButton.Universal"
 android:layout_width="match_parent" android:layout_height="0dp" android:layout_weight="1"
 android:drawableStart="@drawable/{icon}" android:drawableEnd="@drawable/mp_chevron" android:drawableTint="#00E5FF"
 android:textColor="#F2F7FF" android:textStyle="bold" android:textAllCaps="false" android:text="{text}" {extra}/>
'''
def label(text, color, size, extra=''):
    return f'<TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="{text}" android:textColor="{color}" android:textSize="@dimen/{size}" {extra}/>\n'

menu = (item('news_button','ic_px_book','About Skynet Launcher')
 + item('custom_control_button','ic_px_gamepad','Manage Control Layouts')
 + item('open_files_button','ic_px_folder','Open main directory')
 + item('install_jar_button','ic_px_java_run','Execute .jar file')
 + item('share_logs_button','ic_px_sharelog','Download logs')
 + item('social_media_button','ic_social_media','@string/mcl_button_social_media','android:visibility="gone"'))

home = f'''<LinearLayout {NS} android:id="@+id/fragment_menu_main" android:layout_width="match_parent" android:layout_height="match_parent"
 android:orientation="horizontal" android:padding="8dp" android:background="#050C17">
<LinearLayout android:layout_width="0dp" android:layout_height="match_parent" android:layout_weight="26" android:orientation="vertical"
 android:background="@drawable/mp_panel" android:paddingHorizontal="4dp">
{label('MENU','#00E5FF','_9ssp','android:textStyle="bold" android:letterSpacing="0.1" android:padding="8dp"')}{menu}</LinearLayout>
<LinearLayout android:layout_width="0dp" android:layout_height="match_parent" android:layout_weight="74" android:layout_marginStart="10dp" android:orientation="vertical">
<FrameLayout android:layout_width="match_parent" android:layout_height="0dp" android:layout_weight="1" android:background="@drawable/mp_panel" android:padding="1dp">
<ImageView android:layout_width="match_parent" android:layout_height="match_parent" android:scaleType="centerCrop" android:src="@drawable/mp_scene" android:importantForAccessibility="no"/>
<View android:layout_width="match_parent" android:layout_height="match_parent" android:background="@drawable/mp_shade"/>
<LinearLayout android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_gravity="center_vertical" android:layout_marginStart="16dp" android:orientation="vertical">
{label('CYBER CORE // NILOY23','#00E5FF','_9ssp','android:textStyle="bold" android:letterSpacing="0.08"')}{label('Your world,&#10;one tap away.','#FFFFFF','_22ssp','android:textStyle="bold"')}{label('Versions, mods, worlds and controls — all in one launcher.','#A9B8D0','_9ssp','android:layout_marginTop="6dp"')}</LinearLayout>
</FrameLayout>
<LinearLayout android:layout_width="match_parent" android:layout_height="@dimen/_48sdp" android:layout_marginTop="8dp" android:orientation="horizontal">
<com.kdt.mcgui.mcVersionSpinner android:id="@+id/mc_version_spinner" android:layout_width="0dp" android:layout_height="match_parent" android:layout_weight="1"
 android:background="@drawable/mp_panel" android:drawableEnd="@drawable/spinner_arrow" app:drawableEndPadding="@dimen/_1sdp" app:drawableEndSize="@dimen/_12sdp"
 app:drawableStartIntegerScaling="true" app:drawableStartSize="@dimen/_30sdp"/>
<ImageButton android:id="@+id/edit_profile_button" android:layout_width="@dimen/_48sdp" android:layout_height="match_parent" android:layout_marginStart="6dp"
 android:background="@drawable/mp_panel" android:src="@drawable/ic_sharp_settings_24" android:tint="#00E5FF" android:contentDescription="@null"/>
<androidx.appcompat.widget.AppCompatButton android:id="@+id/play_button" android:layout_width="@dimen/_160sdp" android:layout_height="match_parent" android:layout_marginStart="8dp"
 android:background="@drawable/mp_play" android:text="▶   Launch Game" android:textAllCaps="false" android:textColor="#04121F" android:textStyle="bold" android:textSize="@dimen/_13ssp"/>
</LinearLayout></LinearLayout></LinearLayout>
'''
bar = f'''<androidx.constraintlayout.widget.ConstraintLayout {NS} android:layout_width="match_parent" android:layout_height="match_parent" android:background="#050C17">
<TextView android:id="@+id/skynet_title" android:layout_width="wrap_content" android:layout_height="@dimen/_38sdp" android:gravity="center_vertical"
 android:paddingStart="14dp" android:text="Skynet Launcher" android:textColor="#FFFFFF" android:textStyle="bold" android:textSize="@dimen/_13ssp"
 app:layout_constraintStart_toStartOf="parent" app:layout_constraintTop_toTopOf="parent"/>
<com.kdt.mcgui.AccountSpinner android:id="@+id/account_spinner" android:layout_width="@dimen/_180sdp" android:layout_height="@dimen/_38sdp"
 android:dropDownWidth="@dimen/_200sdp" android:dropDownVerticalOffset="@dimen/_38sdp"
 app:layout_constraintEnd_toStartOf="@+id/setting_button" app:layout_constraintTop_toTopOf="parent"/>
<ImageButton android:id="@+id/setting_button" android:layout_width="@dimen/_42sdp" android:layout_height="@dimen/_38sdp"
 android:background="?attr/selectableItemBackground" android:src="@drawable/ic_sharp_settings_24" android:scaleType="fitCenter" android:padding="6dp"
 app:layout_constraintEnd_toEndOf="parent" app:layout_constraintTop_toTopOf="parent"/>
<androidx.fragment.app.FragmentContainerView android:id="@+id/container_fragment" android:name="git.artdeell.mojo.fragments.MainMenuFragment"
 android:layout_width="match_parent" android:layout_height="0dp"
 app:layout_constraintTop_toBottomOf="@+id/account_spinner" app:layout_constraintBottom_toTopOf="@+id/progress_layout"/>
<com.kdt.mcgui.ProgressLayout android:id="@+id/progress_layout" android:layout_width="match_parent" android:layout_height="wrap_content"
 android:visibility="gone" app:layout_constraintBottom_toBottomOf="parent"/>
</androidx.constraintlayout.widget.ConstraintLayout>
'''
S = 'xmlns:android="http://schemas.android.com/apk/res/android"'
for d in ('layout','layout-land'):
    write(f'res/{d}/fragment_launcher.xml', home)
    write(f'res/{d}/activity_mojo_ui.xml', bar)
write('res/drawable/mp_panel.xml', f'<shape {S}><solid android:color="#0A1628"/><stroke android:width="1dp" android:color="#17405A"/><corners android:radius="14dp"/></shape>\n')
write('res/drawable/mp_play.xml', f'<shape {S}><gradient android:startColor="#00E5FF" android:endColor="#0099E6"/><corners android:radius="14dp"/></shape>\n')
write('res/drawable/mp_shade.xml', f'<shape {S}><gradient android:startColor="#CC050C17" android:endColor="#00050C17"/></shape>\n')
write('res/drawable/mp_chevron.xml', f'<vector {S} android:width="14dp" android:height="14dp" android:viewportWidth="24" android:viewportHeight="24"><path android:strokeColor="#00E5FF" android:strokeWidth="3" android:pathData="M9,5l7,7l-7,7"/></vector>\n')

act = root/'java/git/artdeell/mojo/LauncherActivity.java'
act.write_text(act.read_text().replace('R.drawable.ic_px_sliders', 'R.drawable.ic_sharp_settings_24'))
s = root/'res/values/strings.xml'
s.write_text(re.sub(r'(name="app_short_name"[^>]*>)[^<]*', r'\1Skynet Launcher', s.read_text()))

src = pathlib.Path('mp_scene.jpg')
assert src.exists(), 'mp_scene.jpg upload kora nei (repo root e din)'
scene = root/'res/drawable-nodpi/mp_scene.jpg'
scene.parent.mkdir(parents=True, exist_ok=True)
shutil.copy(src, scene)
print('home screen patched')

# sob screen-e Skynet-er rong
c = root/'res/values/colors.xml'
t = c.read_text()
for name, val in {'minebutton_color':'#00E5FF','minebutton_secondary':'#112442','background_app':'#050C17',
                  'background_overlay':'#17405A','background_status_bar':'#081222','background_bottom_bar':'#0A1628',
                  'secondary_text':'#A9B8D0'}.items():
    t, n = re.subn(rf'(<color name="{name}">)[^<]*', rf'\g<1>{val}', t)
    assert n == 1, name
c.write_text(t)
print('theme patched')

# ---- Downloads screen ----
def card(i, icon, title, desc):
    return f'''<LinearLayout android:id="@+id/{i}" android:layout_width="0dp" android:layout_height="match_parent" android:layout_weight="1"
 android:layout_margin="5dp" android:orientation="vertical" android:gravity="center" android:padding="10dp" android:background="@drawable/mp_panel" android:clickable="true" android:focusable="true">
<ImageView android:layout_width="@dimen/_44sdp" android:layout_height="@dimen/_44sdp" android:src="@drawable/{icon}" android:tint="#00E5FF"/>
<TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="8dp" android:text="{title}" android:textColor="#FFFFFF" android:textStyle="bold" android:textSize="@dimen/_14ssp"/>
<TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:gravity="center" android:text="{desc}" android:textColor="#A9B8D0" android:textSize="@dimen/_9ssp"/>
</LinearLayout>
'''
def row(*cards):
    return '<LinearLayout android:layout_width="match_parent" android:layout_height="0dp" android:layout_weight="1" android:orientation="horizontal">\n' + ''.join(cards) + '</LinearLayout>\n'
write('res/layout/fragment_downloads.xml', f'''<LinearLayout {NS} android:layout_width="match_parent" android:layout_height="match_parent" android:orientation="vertical" android:padding="8dp" android:background="#050C17">
{label('Downloads','#FFFFFF','_18ssp','android:textStyle="bold" android:layout_marginStart="6dp"')}{label('Mods, modpacks, packs, worlds and shaders','#A9B8D0','_9ssp','android:layout_marginStart="6dp"')}''' +
 row(card('dl_mods','ic_px_java','Mods','Opens Modrinth in browser'), card('dl_modpacks','ic_px_file_dl','Modpacks','Install inside the launcher'), card('dl_shaders','ic_px_zap','Shader Packs','Opens Modrinth in browser')) +
 row(card('dl_resources','ic_px_image','Resource Packs','Opens Modrinth in browser'), card('dl_worlds','ic_px_folder','Worlds','Opens CurseForge in browser')) + '</LinearLayout>\n')

write('java/git/artdeell/mojo/fragments/DownloadsFragment.java', '''package git.artdeell.mojo.fragments;

import android.os.Bundle;
import android.view.View;
import androidx.annotation.NonNull;
import androidx.annotation.Nullable;
import androidx.fragment.app.Fragment;
import git.artdeell.mojo.R;
import git.artdeell.mojo.Tools;

public class DownloadsFragment extends Fragment {
    public static final String TAG = "DownloadsFragment";

    public DownloadsFragment() { super(R.layout.fragment_downloads); }

    @Override
    public void onViewCreated(@NonNull View view, @Nullable Bundle state) {
        view.findViewById(R.id.dl_modpacks).setOnClickListener(v ->
                Tools.swapFragment(requireActivity(), SearchModFragment.class, SearchModFragment.TAG, null));
        link(view, R.id.dl_mods, "https://modrinth.com/mods");
        link(view, R.id.dl_shaders, "https://modrinth.com/shaders");
        link(view, R.id.dl_resources, "https://modrinth.com/resourcepacks");
        link(view, R.id.dl_worlds, "https://www.curseforge.com/minecraft/search?class=worlds");
    }

    private void link(View root, int id, String url) {
        root.findViewById(id).setOnClickListener(v -> Tools.openURL(requireActivity(), url));
    }
}
''')

dl_button = item('downloads_button','ic_px_file_dl','Downloads')
for d in ('layout','layout-land'):
    f = root/f'res/{d}/fragment_launcher.xml'
    x = f.read_text()
    mark = '<com.kdt.mcgui.LauncherMenuButton android:id="@+id/custom_control_button"'
    assert mark in x
    f.write_text(x.replace(mark, dl_button + mark, 1))
m = root/'java/git/artdeell/mojo/fragments/MainMenuFragment.java'
j = m.read_text()
mark = '        mNewsButton.setOnClickListener('
assert mark in j, 'MainMenuFragment changed'
m.write_text(j.replace(mark, '''        view.findViewById(R.id.downloads_button).setOnClickListener(v ->
                Tools.swapFragment(requireActivity(), DownloadsFragment.class, DownloadsFragment.TAG, null));
''' + mark, 1))
print('downloads added')

# ---- in-app Modrinth install (mods, shaders, resource packs) ----
write('java/git/artdeell/mojo/fragments/ContentBrowserFragment.java', r'''package git.artdeell.mojo.fragments;

import android.graphics.Color;
import android.os.Bundle;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.widget.*;
import androidx.fragment.app.Fragment;
import org.json.JSONArray;
import org.json.JSONObject;
import java.io.*;
import java.net.*;
import java.util.*;
import java.util.regex.*;
import git.artdeell.mojo.instances.Instance;
import git.artdeell.mojo.instances.Instances;

public class ContentBrowserFragment extends Fragment {
    public static final String TAG = "ContentBrowserFragment";
    private final List<JSONObject> hits = new ArrayList<>();
    private EditText query, version;
    private TextView status;
    private BaseAdapter adapter;
    private String type, folder, loader = "";
    private File gameDir;

    @Override
    public View onCreateView(android.view.LayoutInflater inflater, ViewGroup parent, Bundle state) {
        type = requireArguments().getString("type");
        folder = type.equals("mod") ? "mods" : type.equals("shader") ? "shaderpacks" : "resourcepacks";
        String found = "";
        Instance instance = Instances.loadSelectedInstance();
        if (instance != null) {
            gameDir = instance.getGameDirectory();
            String id = String.valueOf(instance.versionId).toLowerCase(Locale.ROOT);
            Matcher m = Pattern.compile("(?<![\\d.])(1\\.\\d+(\\.\\d+)?|2[6-9]\\.\\d+(\\.\\d+)?)(?![\\d.])").matcher(id);
            if (m.find()) found = m.group(1);
            for (String l : new String[]{"neoforge", "fabric", "quilt", "forge"})
                if (id.contains(l)) { loader = l; break; }
        }
        LinearLayout root = new LinearLayout(requireContext());
        root.setOrientation(LinearLayout.VERTICAL);
        root.setBackgroundColor(Color.parseColor("#050C17"));
        root.setPadding(20, 12, 20, 0);
        LinearLayout bar = new LinearLayout(requireContext());
        query = field("Search", "");
        version = field("MC version", found);
        Button go = new Button(requireContext());
        go.setText("Search");
        go.setOnClickListener(v -> search());
        bar.addView(query, new LinearLayout.LayoutParams(0, -2, 3));
        bar.addView(version, new LinearLayout.LayoutParams(0, -2, 1));
        bar.addView(go);
        root.addView(bar);
        status = text("", "#00E5FF", 14);
        root.addView(status);
        ListView list = new ListView(requireContext());
        adapter = new BaseAdapter() {
            public int getCount() { return hits.size(); }
            public Object getItem(int i) { return hits.get(i); }
            public long getItemId(int i) { return i; }
            public View getView(int i, View old, ViewGroup p) {
                JSONObject h = hits.get(i);
                LinearLayout row = new LinearLayout(requireContext());
                row.setOrientation(LinearLayout.VERTICAL);
                row.setPadding(24, 18, 24, 18);
                row.addView(text(h.optString("title"), "#FFFFFF", 17));
                row.addView(text(h.optString("description"), "#A9B8D0", 13));
                row.addView(text(h.optString("author") + "   Downloads: " + h.optInt("downloads") + "   Tap to install", "#00E5FF", 12));
                return row;
            }
        };
        list.setAdapter(adapter);
        list.setOnItemClickListener((a, v, i, id) -> install(hits.get(i)));
        root.addView(list, new LinearLayout.LayoutParams(-1, 0, 1));
        search();
        return root;
    }

    private EditText field(String hint, String value) {
        EditText e = new EditText(requireContext());
        e.setHint(hint); e.setText(value); e.setSingleLine(true);
        e.setTextColor(Color.WHITE); e.setHintTextColor(Color.GRAY);
        return e;
    }

    private TextView text(String s, String color, int sp) {
        TextView t = new TextView(requireContext());
        t.setText(s); t.setTextColor(Color.parseColor(color)); t.setTextSize(sp);
        t.setGravity(Gravity.START);
        return t;
    }

    private static HttpURLConnection open(String url) throws IOException {
        HttpURLConnection c = (HttpURLConnection) new URL(url).openConnection();
        c.setRequestProperty("User-Agent", "Niloy109/MojoLauncher");
        c.setConnectTimeout(15000); c.setReadTimeout(30000);
        if (c.getResponseCode() != 200) throw new IOException("HTTP " + c.getResponseCode());
        return c;
    }

    private static String get(String url) throws IOException {
        try (InputStream in = open(url).getInputStream();
             Scanner s = new Scanner(in, "UTF-8").useDelimiter("\\A")) {
            return s.hasNext() ? s.next() : "";
        }
    }

    private static String enc(String s) throws IOException { return URLEncoder.encode(s, "UTF-8"); }

    private void ui(Runnable r) {
        if (getActivity() != null) getActivity().runOnUiThread(r);
    }

    private void search() {
        String q = query.getText().toString(), v = version.getText().toString().trim();
        status.setText("Loading...");
        new Thread(() -> {
            try {
                JSONArray facets = new JSONArray().put(new JSONArray().put("project_type:" + type));
                if (!v.isEmpty()) facets.put(new JSONArray().put("versions:" + v));
                if (type.equals("mod") && !loader.isEmpty()) facets.put(new JSONArray().put("categories:" + loader));
                JSONArray a = new JSONObject(get("https://api.modrinth.com/v2/search?limit=40&query=" + enc(q)
                        + "&facets=" + enc(facets.toString()))).getJSONArray("hits");
                ui(() -> {
                    hits.clear();
                    for (int i = 0; i < a.length(); i++) hits.add(a.optJSONObject(i));
                    adapter.notifyDataSetChanged();
                    status.setText(hits.isEmpty() ? "Nothing found" : "");
                });
            } catch (Exception e) {
                ui(() -> status.setText("Search failed: " + e.getMessage()));
            }
        }).start();
    }

    private void install(JSONObject hit) {
        String v = version.getText().toString().trim();
        if (gameDir == null) { status.setText("Select a game version first"); return; }
        if (v.isEmpty()) { status.setText("Type the MC version first"); return; }
        if (type.equals("mod") && loader.isEmpty()) { status.setText("Mods need a Fabric, Forge, NeoForge or Quilt version"); return; }
        status.setText("Downloading " + hit.optString("title") + "...");
        new Thread(() -> {
            try {
                String url = "https://api.modrinth.com/v2/project/" + hit.getString("project_id")
                        + "/version?game_versions=" + enc("[\"" + v + "\"]");
                if (type.equals("mod")) url += "&loaders=" + enc("[\"" + loader + "\"]");
                JSONArray versions = new JSONArray(get(url));
                if (versions.length() == 0) throw new IOException("no file for " + v);
                JSONArray files = versions.getJSONObject(0).getJSONArray("files");
                JSONObject file = files.getJSONObject(0);
                for (int i = 0; i < files.length(); i++)
                    if (files.getJSONObject(i).optBoolean("primary")) file = files.getJSONObject(i);
                File dir = new File(gameDir, folder);
                if (!dir.isDirectory() && !dir.mkdirs()) throw new IOException("cannot create " + folder);
                File out = new File(dir, new File(file.getString("filename")).getName());
                File part = new File(dir, out.getName() + ".part");
                try (InputStream in = open(file.getString("url")).getInputStream();
                     OutputStream o = new FileOutputStream(part)) {
                    byte[] buf = new byte[16384];
                    for (int n; (n = in.read(buf)) != -1; ) o.write(buf, 0, n);
                }
                if (!part.renameTo(out)) throw new IOException("cannot save file");
                ui(() -> status.setText("Installed to " + folder + ": " + out.getName()));
            } catch (Exception e) {
                ui(() -> status.setText("Install failed: " + e.getMessage()));
            }
        }).start();
    }
}
''')
f = root/'java/git/artdeell/mojo/fragments/DownloadsFragment.java'
j = f.read_text()
for i, t in (('dl_mods','mod'), ('dl_shaders','shader'), ('dl_resources','resourcepack')):
    j, n = re.subn(rf'link\(view, R\.id\.{i}, "[^"]*"\);', f'browse(view, R.id.{i}, "{t}");', j)
    assert n == 1
j = j.replace('    private void link(', '''    private void browse(View root, int id, String type) {
        root.findViewById(id).setOnClickListener(v -> {
            Bundle args = new Bundle();
            args.putString("type", type);
            Tools.swapFragment(requireActivity(), ContentBrowserFragment.class, ContentBrowserFragment.TAG, args);
        });
    }

    private void link(''')
f.write_text(j)
x = root/'res/layout/fragment_downloads.xml'
x.write_text(x.read_text().replace('Opens Modrinth in browser', 'Install inside the launcher'))
print('in-app install added')

# ---- add your own files (mods, shaders, resource packs, worlds) ----
def sub(text, old, new):
    assert old in text, old
    return text.replace(old, new, 1)
b = root/'java/git/artdeell/mojo/fragments/ContentBrowserFragment.java'
j = b.read_text()
j = sub(j, 'private File gameDir;', '''private File gameDir;
    private final androidx.activity.result.ActivityResultLauncher<String> picker = registerForActivityResult(
            new androidx.activity.result.contract.ActivityResultContracts.GetMultipleContents(), this::addFiles);''')
j = sub(j, 'folder = type.equals("mod") ? "mods" : type.equals("shader") ? "shaderpacks" : "resourcepacks";',
    'folder = type.equals("mod") ? "mods" : type.equals("shader") ? "shaderpacks" : type.equals("world") ? "saves" : "resourcepacks";')
j = sub(j, '        root.addView(bar);\n', '''        root.addView(bar);
        Button add = new Button(requireContext());
        add.setText("Add from file");
        add.setOnClickListener(v -> {
            if (gameDir == null) status.setText("Select a game version first");
            else picker.launch("*/*");
        });
        root.addView(add);
        if (type.equals("world")) bar.setVisibility(View.GONE);
''')
j = sub(j, '        search();\n        return root;', '        if (!type.equals("world")) search();\n        return root;')
j = sub(j, '    private void install(JSONObject hit) {', '''    private void addFiles(List<android.net.Uri> uris) {
        if (uris.isEmpty() || gameDir == null) return;
        android.content.Context context = requireContext().getApplicationContext();
        status.setText("Adding...");
        new Thread(() -> {
            int done = 0;
            String error = "";
            for (android.net.Uri uri : uris) {
                try {
                    addOne(context, uri);
                    done++;
                } catch (Exception e) {
                    error = "  Failed: " + e.getMessage();
                }
            }
            String message = done + " added to " + folder + error;
            ui(() -> status.setText(message));
        }).start();
    }

    private void addOne(android.content.Context context, android.net.Uri uri) throws IOException {
        String name = git.artdeell.mojo.Tools.getFileName(context, uri);
        if (name == null) throw new IOException("unknown file name");
        name = new File(name).getName();
        String ext = type.equals("mod") ? ".jar" : ".zip";
        if (!name.toLowerCase(Locale.ROOT).endsWith(ext)) throw new IOException(name + " is not a " + ext + " file");
        File dir = new File(gameDir, folder);
        if (!dir.isDirectory() && !dir.mkdirs()) throw new IOException("cannot create " + folder);
        File temp = File.createTempFile("add", ".tmp", context.getCacheDir());
        try {
            try (InputStream in = context.getContentResolver().openInputStream(uri)) {
                if (in == null) throw new IOException("cannot open " + name);
                copy(in, temp);
            }
            if (type.equals("world")) {
                unzipWorld(temp, new File(dir, name.substring(0, name.length() - 4)));
                return;
            }
            File out = new File(dir, name);
            if (out.exists()) throw new IOException(name + " already exists");
            try (InputStream in = new FileInputStream(temp)) { copy(in, out); }
        } finally {
            temp.delete();
        }
    }

    private static void copy(InputStream in, File out) throws IOException {
        try (OutputStream o = new FileOutputStream(out)) {
            byte[] buf = new byte[16384];
            for (int n; (n = in.read(buf)) != -1; ) o.write(buf, 0, n);
        }
    }

    private static void unzipWorld(File zip, File world) throws IOException {
        if (world.exists()) throw new IOException(world.getName() + " already exists");
        try (java.util.zip.ZipFile z = new java.util.zip.ZipFile(zip)) {
            String prefix = null;
            for (java.util.zip.ZipEntry e : Collections.list(z.entries())) {
                String n = e.getName();
                if ((n.equals("level.dat") || n.endsWith("/level.dat"))
                        && (prefix == null || n.length() - 9 < prefix.length()))
                    prefix = n.substring(0, n.length() - 9);
            }
            if (prefix == null) throw new IOException("no world (level.dat) inside the zip");
            String safe = world.getCanonicalPath() + File.separator;
            for (java.util.zip.ZipEntry e : Collections.list(z.entries())) {
                if (e.isDirectory() || !e.getName().startsWith(prefix)) continue;
                File out = new File(world, e.getName().substring(prefix.length()));
                if (!out.getCanonicalPath().startsWith(safe)) throw new IOException("unsafe zip");
                File parent = out.getParentFile();
                if (!parent.isDirectory() && !parent.mkdirs()) throw new IOException("cannot create folder");
                try (InputStream in = z.getInputStream(e)) { copy(in, out); }
            }
        }
    }

    private void install(JSONObject hit) {''')
b.write_text(j)
f = root/'java/git/artdeell/mojo/fragments/DownloadsFragment.java'
j = f.read_text()
j, n = re.subn(r'link\(view, R\.id\.dl_worlds, "[^"]*"\);', 'browse(view, R.id.dl_worlds, "world");', j)
assert n == 1
f.write_text(j)
x = root/'res/layout/fragment_downloads.xml'
x.write_text(x.read_text().replace('Opens CurseForge in browser', 'Add from a zip file'))
print('file upload added')

# ---- launcher khulle landscape, ber hole phone ager moto ----
mf = root/'AndroidManifest.xml'
t = mf.read_text()
for name in ('.TestStorageActivity', '.MissingStorageActivity', '.LauncherActivity'):
    tag = re.search(rf'<activity\s+android:name="{re.escape(name)}"[^>]*>', t)
    assert tag, name
    if 'screenOrientation' not in tag.group(0):
        t = t.replace(f'android:name="{name}"', f'android:name="{name}" android:screenOrientation="sensorLandscape"', 1)
mf.write_text(t)
print('landscape locked')

# ---- Settings (side tabs, Mojo-r sob setting) + Version Management ----
def head(title, extra=''):
    return label(title,'#FFFFFF','_16ssp','android:textStyle="bold" android:padding="6dp" '+extra)
def btn(i, text, w='match_parent'):
    return f'<Button android:id="@+id/{i}" android:layout_width="{w}" android:layout_height="wrap_content" android:text="{text}" android:textAllCaps="false" android:textColor="#04121F" android:textStyle="bold" android:background="@drawable/mp_play" android:paddingHorizontal="16dp"/>\n'

tabs = [('tab_video','Video','LauncherPreferenceVideoFragment'), ('tab_controls','Controls','LauncherPreferenceControlFragment'),
        ('tab_java','Game &amp; Java','LauncherPreferenceJavaFragment'), ('tab_misc','Miscellaneous','LauncherPreferenceMiscellaneousFragment'),
        ('tab_exp','Experimental','LauncherPreferenceExperimentalFragment'), 
        *([('tab_discord','Discord Presence','DiscordPreferenceFragment')] if (root/'java/git/artdeell/mojo/prefs/screens/DiscordPreferenceFragment.java').exists() else []),
        ('tab_launcher','Launcher','LauncherPreferenceFragment')]
buttons = ''.join(f'<TextView android:id="@+id/{i}" android:layout_width="match_parent" android:layout_height="0dp" android:layout_weight="1" android:gravity="center_vertical" android:paddingStart="14dp" android:text="{t}" android:textColor="#FFFFFF" android:textStyle="bold" android:background="?android:attr/selectableItemBackground"/>\n' for i,t,_ in tabs)
write('res/layout/fragment_settings_hub.xml', f'''<LinearLayout {NS} android:layout_width="match_parent" android:layout_height="match_parent" android:orientation="horizontal" android:padding="8dp" android:background="#050C17">
<LinearLayout android:layout_width="0dp" android:layout_height="match_parent" android:layout_weight="22" android:orientation="vertical" android:background="@drawable/mp_panel" android:padding="4dp">
{buttons}</LinearLayout>
<FrameLayout android:id="@+id/hub_content" android:layout_width="0dp" android:layout_height="match_parent" android:layout_weight="78" android:layout_marginStart="10dp" android:background="@drawable/mp_panel" android:padding="4dp"/>
</LinearLayout>
''')
cases = '\n'.join(f'        tab(view, R.id.{i}, git.artdeell.mojo.prefs.screens.{c}.class);' for i,_,c in tabs)
write('java/git/artdeell/mojo/fragments/SettingsHubFragment.java', f'''package git.artdeell.mojo.fragments;

import android.os.Bundle;
import android.view.View;
import androidx.annotation.NonNull;
import androidx.annotation.Nullable;
import androidx.fragment.app.Fragment;
import git.artdeell.mojo.R;

public class SettingsHubFragment extends Fragment {{
    private View selected;

    public SettingsHubFragment() {{ super(R.layout.fragment_settings_hub); }}

    @Override
    public void onViewCreated(@NonNull View view, @Nullable Bundle state) {{
{cases}
        if (getChildFragmentManager().findFragmentById(R.id.hub_content) == null)
            view.findViewById(R.id.tab_video).performClick();
    }}

    private void tab(View root, int id, Class<? extends Fragment> target) {{
        root.findViewById(id).setOnClickListener(v -> {{
            if (selected != null) selected.setBackgroundColor(0);
            selected = v;
            v.setBackgroundResource(R.drawable.mp_selected);
            getChildFragmentManager().beginTransaction().replace(R.id.hub_content, target, null).commit();
        }});
    }}
}}
''')
write('res/drawable/mp_selected.xml', f'<shape {S}><solid android:color="#0F3A55"/><stroke android:width="2dp" android:color="#00E5FF"/><corners android:radius="14dp"/></shape>\n')

write('res/layout/fragment_versions.xml', f'''<LinearLayout {NS} android:layout_width="match_parent" android:layout_height="match_parent" android:orientation="vertical" android:padding="10dp" android:background="#050C17">
<LinearLayout android:layout_width="match_parent" android:layout_height="wrap_content" android:orientation="horizontal" android:gravity="center_vertical" android:padding="8dp" android:background="@drawable/mp_panel">
{head('Version Management','android:layout_marginEnd="16dp"')}<View android:layout_width="0dp" android:layout_height="1dp" android:layout_weight="1"/>
{btn('version_edit','Edit selected','wrap_content')}<View android:layout_width="8dp" android:layout_height="1dp"/>
{btn('version_new','Install new version','wrap_content')}</LinearLayout>
<ScrollView android:layout_width="match_parent" android:layout_height="0dp" android:layout_weight="1" android:layout_marginTop="8dp" android:background="@drawable/mp_panel" android:padding="8dp">
<LinearLayout android:id="@+id/version_list" android:layout_width="match_parent" android:layout_height="wrap_content" android:orientation="vertical"/>
</ScrollView></LinearLayout>
''')
write('java/git/artdeell/mojo/fragments/VersionsFragment.java', '''package git.artdeell.mojo.fragments;

import android.graphics.Color;
import android.os.Bundle;
import android.view.View;
import android.widget.LinearLayout;
import android.widget.TextView;
import androidx.annotation.NonNull;
import androidx.annotation.Nullable;
import androidx.fragment.app.Fragment;
import git.artdeell.mojo.R;
import git.artdeell.mojo.Tools;
import git.artdeell.mojo.instances.DisplayInstance;
import git.artdeell.mojo.instances.Instances;

public class VersionsFragment extends Fragment {
    public static final String TAG = "VersionsFragment";

    public VersionsFragment() { super(R.layout.fragment_versions); }

    @Override
    public void onViewCreated(@NonNull View view, @Nullable Bundle state) {
        view.findViewById(R.id.version_new).setOnClickListener(v ->
                Tools.swapFragment(requireActivity(), ProfileTypeSelectFragment.class, ProfileTypeSelectFragment.TAG, null));
        view.findViewById(R.id.version_edit).setOnClickListener(v ->
                Tools.swapFragment(requireActivity(), InstanceEditorFragment.class, InstanceEditorFragment.TAG, null));
        show(view.findViewById(R.id.version_list), -1);
    }

    private void show(LinearLayout list, int picked) {
        list.removeAllViews();
        try {
            Instances instances = Instances.loadDisplay();
            int selected = picked < 0 ? instances.selectedIndex : picked;
            for (int i = 0; i < instances.list.size(); i++) {
                DisplayInstance instance = instances.list.get(i);
                int index = i;
                String name = instance.name == null || instance.name.isEmpty() ? String.valueOf(instance.versionId) : instance.name;
                TextView row = row(name + "\\n" + instance.versionId + (i == selected ? "    SELECTED" : ""));
                row.setBackgroundResource(i == selected ? R.drawable.mp_selected : R.drawable.mp_panel);
                row.setOnClickListener(v -> {
                    Instances.setSelectedInstance(instance);
                    show(list, index);
                });
                LinearLayout.LayoutParams p = new LinearLayout.LayoutParams(-1, -2);
                p.bottomMargin = 12;
                list.addView(row, p);
            }
        } catch (Exception e) {
            list.addView(row("Could not load versions: " + e.getMessage()));
        }
    }

    private TextView row(String text) {
        TextView t = new TextView(requireContext());
        t.setText(text);
        t.setTextColor(Color.WHITE);
        t.setTextSize(16);
        t.setPadding(32, 24, 32, 24);
        return t;
    }
}
''')
for d in ('layout','layout-land'):
    f = root/f'res/{d}/fragment_launcher.xml'
    f.write_text(sub(f.read_text(), '<com.kdt.mcgui.LauncherMenuButton android:id="@+id/custom_control_button"',
        item('versions_button','ic_px_runtime_mgr','Version Management') + '<com.kdt.mcgui.LauncherMenuButton android:id="@+id/custom_control_button"'))
m.write_text(sub(m.read_text(), '        mNewsButton.setOnClickListener(', '''        view.findViewById(R.id.versions_button).setOnClickListener(v ->
                Tools.swapFragment(requireActivity(), VersionsFragment.class, VersionsFragment.TAG, null));
        mNewsButton.setOnClickListener('''))
act.write_text(sub(act.read_text(), 'LauncherPreferenceFragment.class, SETTING_FRAGMENT_TAG',
    'git.artdeell.mojo.fragments.SettingsHubFragment.class, SETTING_FRAGMENT_TAG'))
print('settings + versions done')
