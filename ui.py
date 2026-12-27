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

# ---- Game directory: launcher-er bhetorei file manager ----
def vector(name, path):
    write(f'res/drawable/{name}.xml', f'<vector {S} android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24"><path android:fillColor="#FFFFFF" android:pathData="{path}"/></vector>\n')
vector('mp_refresh', 'M17.65,6.35C16.2,4.9 14.21,4 12,4c-4.42,0 -8,3.58 -8,8s3.58,8 8,8c3.73,0 6.84,-2.55 7.73,-6h-2.08c-0.82,2.33 -3.04,4 -5.65,4 -3.31,0 -6,-2.69 -6,-6s2.69,-6 6,-6c1.66,0 3.14,0.69 4.22,1.78L13,11h7V4l-2.35,2.35z')
vector('mp_search', 'M15.5,14h-0.79l-0.28,-0.27C15.41,12.59 16,11.11 16,9.5 16,5.91 13.09,3 9.5,3S3,5.91 3,9.5 5.91,16 9.5,16c1.61,0 3.09,-0.59 4.23,-1.57l0.27,0.28v0.79l5,4.99L20.49,19l-4.99,-5zM9.5,14C7.01,14 5,11.99 5,9.5S7.01,5 9.5,5 14,7.01 14,9.5 11.99,14 9.5,14z')
vector('mp_new_file', 'M14,2H6C4.9,2 4,2.9 4,4v16c0,1.1 0.9,2 2,2h12c1.1,0 2,-0.9 2,-2V8L14,2zM16,16h-3v3h-2v-3H8v-2h3v-3h2v3h3v2zM13,9V3.5L18.5,9H13z')
vector('mp_plus', 'M19,13h-6v6h-2v-6H5v-2h6V5h2v6h6v2z')
vector('mp_close', 'M19,6.41L17.59,5 12,10.59 6.41,5 5,6.41 10.59,12 5,17.59 6.41,19 12,13.41 17.59,19 19,17.59 13.41,12z')

write('java/git/artdeell/mojo/fragments/FileManagerFragment.java', r'''package git.artdeell.mojo.fragments;

import android.app.AlertDialog;
import android.content.res.ColorStateList;
import android.graphics.Color;
import android.os.Bundle;
import android.os.Environment;
import android.view.Gravity;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.*;
import androidx.fragment.app.Fragment;
import java.io.File;
import java.io.IOException;
import java.text.SimpleDateFormat;
import java.util.*;
import git.artdeell.mojo.R;
import git.artdeell.mojo.Tools;

public class FileManagerFragment extends Fragment {
    public static final String TAG = "FileManagerFragment";
    private final List<File> items = new ArrayList<>();
    private final Set<File> selected = new HashSet<>();
    private File current;
    private String filter = "";
    private boolean multi;
    private TextView pathView;
    private Button deleteButton;
    private BaseAdapter adapter;

    @Override
    public View onCreateView(LayoutInflater inflater, ViewGroup parent, Bundle state) {
        if (current == null) current = new File(Tools.DIR_GAME_HOME);
        multi = false;
        selected.clear();

        LinearLayout root = box(LinearLayout.HORIZONTAL);
        root.setBackgroundColor(Color.parseColor("#050C17"));
        root.setPadding(dp(8), dp(8), dp(8), dp(8));

        LinearLayout left = box(LinearLayout.VERTICAL);
        left.setBackgroundResource(R.drawable.mp_panel);
        left.setPadding(dp(8), dp(8), dp(8), dp(8));
        pathView = text("", "#FFFFFF", 14);
        left.addView(pathView);
        ListView list = new ListView(requireContext());
        list.setDivider(null);
        list.setDividerHeight(dp(6));
        adapter = new BaseAdapter() {
            public int getCount() { return items.size(); }
            public Object getItem(int i) { return items.get(i); }
            public long getItemId(int i) { return i; }
            public View getView(int i, View old, ViewGroup p) { return row(items.get(i)); }
        };
        list.setAdapter(adapter);
        list.setOnItemClickListener((a, v, i, id) -> open(items.get(i)));
        list.setOnItemLongClickListener((a, v, i, id) -> {
            if (!isUp(items.get(i))) options(items.get(i));
            return true;
        });
        LinearLayout.LayoutParams listParams = new LinearLayout.LayoutParams(-1, 0, 1);
        listParams.topMargin = dp(6);
        left.addView(list, listParams);
        root.addView(left, new LinearLayout.LayoutParams(0, -1, 68));

        LinearLayout right = box(LinearLayout.VERTICAL);
        right.setGravity(Gravity.BOTTOM);
        right.setPadding(dp(10), 0, 0, 0);
        deleteButton = new Button(requireContext());
        deleteButton.setVisibility(View.GONE);
        deleteButton.setOnClickListener(v -> confirmDelete(new ArrayList<>(selected)));
        right.addView(deleteButton);
        CheckBox check = new CheckBox(requireContext());
        check.setText("Enable multi-select mode");
        check.setTextColor(Color.WHITE);
        check.setOnCheckedChangeListener((b, on) -> {
            multi = on;
            selected.clear();
            update();
        });
        right.addView(check);
        right.addView(link("Software private directory",
                v -> go(requireContext().getFilesDir().getParentFile())));
        right.addView(link("External storage directory",
                v -> go(Environment.getExternalStorageDirectory())));
        LinearLayout bar = box(LinearLayout.HORIZONTAL);
        tool(bar, R.drawable.mp_refresh, "Refresh", v -> { filter = ""; load(); });
        tool(bar, R.drawable.mp_search, "Search", v -> ask("Search in this folder", filter, s -> { filter = s; load(); }));
        tool(bar, R.drawable.mp_new_file, "New file", v -> ask("New file name", "", s -> create(s, false)));
        tool(bar, R.drawable.mp_plus, "New folder", v -> ask("New folder name", "", s -> create(s, true)));
        tool(bar, R.drawable.mp_close, "Close", v -> Tools.removeCurrentFragment(requireActivity()));
        right.addView(bar);
        root.addView(right, new LinearLayout.LayoutParams(0, -1, 32));

        load();
        return root;
    }

    private boolean isUp(File file) { return file.getName().equals(".."); }

    private void go(File dir) {
        if (dir == null || dir.listFiles() == null) {
            toast("Cannot open this folder (no permission)");
            return;
        }
        current = dir;
        filter = "";
        selected.clear();
        load();
    }

    private void load() {
        items.clear();
        File[] files = current.listFiles();
        if (files != null) {
            Arrays.sort(files, (a, b) -> a.isDirectory() != b.isDirectory()
                    ? (a.isDirectory() ? -1 : 1) : a.getName().compareToIgnoreCase(b.getName()));
            String query = filter.toLowerCase(Locale.ROOT);
            for (File f : files)
                if (f.getName().toLowerCase(Locale.ROOT).contains(query)) items.add(f);
        }
        selected.retainAll(items);
        if (current.getParentFile() != null) items.add(0, new File(current, ".."));
        String storage = Environment.getExternalStorageDirectory().getAbsolutePath();
        String path = current.getAbsolutePath();
        if (path.startsWith(storage)) path = "." + path.substring(storage.length());
        pathView.setText(filter.isEmpty() ? path : path + "   (search: " + filter + ")");
        update();
    }

    private void update() {
        deleteButton.setVisibility(multi && !selected.isEmpty() ? View.VISIBLE : View.GONE);
        deleteButton.setText("Delete selected (" + selected.size() + ")");
        adapter.notifyDataSetChanged();
    }

    private void open(File file) {
        if (isUp(file)) {
            go(current.getParentFile());
        } else if (multi) {
            if (!selected.remove(file)) selected.add(file);
            update();
        } else if (file.isDirectory()) {
            go(file);
        } else {
            external(file, false);
        }
    }

    private void external(File file, boolean share) {
        try {
            Tools.openPath(requireContext(), file, share);
        } catch (Exception e) {
            toast("No app can open this file");
        }
    }

    private void options(File file) {
        String[] actions = file.isDirectory() ? new String[]{"Rename", "Delete"}
                : new String[]{"Rename", "Delete", "Share"};
        new AlertDialog.Builder(requireContext()).setTitle(file.getName())
                .setItems(actions, (d, which) -> {
                    if (which == 0) ask("Rename", file.getName(), s -> rename(file, s));
                    else if (which == 1) confirmDelete(Collections.singletonList(file));
                    else external(file, true);
                }).show();
    }

    private boolean badName(String name) {
        boolean bad = name.isEmpty() || name.contains("/") || name.equals(".") || name.equals("..");
        if (bad) toast("Invalid name");
        return bad;
    }

    private void create(String name, boolean folder) {
        if (badName(name)) return;
        File file = new File(current, name);
        try {
            boolean made = folder ? file.mkdir() : file.createNewFile();
            if (!made) toast("Could not create (already exists?)");
        } catch (IOException e) {
            toast("Could not create: " + e.getMessage());
        }
        load();
    }

    private void rename(File file, String name) {
        if (badName(name)) return;
        File target = new File(file.getParentFile(), name);
        if (target.exists() || !file.renameTo(target)) toast("Could not rename");
        load();
    }

    private void confirmDelete(List<File> files) {
        String what = files.size() == 1 ? files.get(0).getName() : files.size() + " items";
        new AlertDialog.Builder(requireContext())
                .setTitle("Delete " + what + "?")
                .setMessage("This cannot be undone.")
                .setNegativeButton(android.R.string.cancel, null)
                .setPositiveButton("Delete", (d, w) -> new Thread(() -> {
                    boolean ok = true;
                    for (File f : files) ok &= delete(f);
                    boolean success = ok;
                    Tools.runOnUiThread(() -> {
                        if (getView() == null) return;
                        if (!success) toast("Some items could not be deleted");
                        selected.clear();
                        load();
                    });
                }).start()).show();
    }

    private static boolean isLink(File file) {
        try {
            File parent = file.getParentFile().getCanonicalFile();
            File here = new File(parent, file.getName());
            return !here.getCanonicalFile().equals(here);
        } catch (IOException e) {
            return true;
        }
    }

    private static boolean delete(File file) {
        if (file.isDirectory() && !isLink(file)) {
            File[] children = file.listFiles();
            if (children != null) for (File child : children) delete(child);
        }
        return file.delete();
    }

    private View row(File file) {
        LinearLayout row = box(LinearLayout.HORIZONTAL);
        row.setGravity(Gravity.CENTER_VERTICAL);
        row.setPadding(dp(12), dp(8), dp(12), dp(8));
        row.setMinimumHeight(dp(48));
        row.setBackgroundResource(selected.contains(file) ? R.drawable.mp_selected : R.drawable.mp_panel);
        ImageView icon = new ImageView(requireContext());
        icon.setImageResource(isUp(file) || file.isDirectory() ? R.drawable.ic_px_folder : R.drawable.ic_px_file);
        row.addView(icon, new LinearLayout.LayoutParams(dp(22), dp(22)));
        LinearLayout names = box(LinearLayout.VERTICAL);
        names.setPadding(dp(12), 0, 0, 0);
        names.addView(text(file.getName(), "#FFFFFF", 14));
        if (!isUp(file)) names.addView(text(new SimpleDateFormat("yyyy-MM-dd HH:mm:ss", Locale.US)
                .format(new Date(file.lastModified())), "#A9B8D0", 10));
        row.addView(names);
        return row;
    }

    private interface Answer { void accept(String value); }

    private void ask(String title, String value, Answer answer) {
        EditText input = new EditText(requireContext());
        input.setSingleLine(true);
        input.setText(value);
        new AlertDialog.Builder(requireContext()).setTitle(title).setView(input)
                .setNegativeButton(android.R.string.cancel, null)
                .setPositiveButton(android.R.string.ok, (d, w) -> answer.accept(input.getText().toString().trim()))
                .show();
    }

    private View link(String label, View.OnClickListener action) {
        TextView t = text(label, "#FFFFFF", 14);
        t.setCompoundDrawablesWithIntrinsicBounds(R.drawable.ic_px_folder, 0, 0, 0);
        t.setCompoundDrawablePadding(dp(10));
        t.setGravity(Gravity.CENTER_VERTICAL);
        t.setPadding(dp(4), dp(10), 0, dp(10));
        t.setOnClickListener(action);
        return t;
    }

    private void tool(LinearLayout bar, int icon, String label, View.OnClickListener action) {
        ImageButton b = new ImageButton(requireContext());
        b.setImageResource(icon);
        b.setImageTintList(ColorStateList.valueOf(Color.WHITE));
        b.setBackgroundColor(Color.TRANSPARENT);
        b.setContentDescription(label);
        b.setOnClickListener(action);
        bar.addView(b, new LinearLayout.LayoutParams(0, dp(44), 1));
    }

    private LinearLayout box(int orientation) {
        LinearLayout l = new LinearLayout(requireContext());
        l.setOrientation(orientation);
        return l;
    }

    private TextView text(String value, String color, int sp) {
        TextView t = new TextView(requireContext());
        t.setText(value);
        t.setTextColor(Color.parseColor(color));
        t.setTextSize(sp);
        return t;
    }

    private int dp(int v) { return Math.round(v * getResources().getDisplayMetrics().density); }

    private void toast(String message) {
        Toast.makeText(requireContext(), message, Toast.LENGTH_SHORT).show();
    }
}
''')
m.write_text(sub(m.read_text(), 'mOpenDirectoryButton.setOnClickListener((v)-> openGameDirectory(v.getContext()));',
    'mOpenDirectoryButton.setOnClickListener(v ->\n                Tools.swapFragment(requireActivity(), FileManagerFragment.class, FileManagerFragment.TAG, null));'))
print('file manager added')

# ---- version box -> Version Management -> Install new version -> loader -> install ----
def jwrite(name, body):
    write(f'java/git/artdeell/mojo/fragments/{name}.java', 'package git.artdeell.mojo.fragments;\n\n' + body)

jwrite('Ui', r'''import android.content.Context;
import android.graphics.Color;
import android.graphics.drawable.GradientDrawable;
import android.view.Gravity;
import android.view.View;
import android.widget.LinearLayout;
import android.widget.TextView;

final class Ui {
    static final String CYAN = "#00E5FF", WHITE = "#FFFFFF", GREY = "#A9B8D0";

    static int dp(Context c, int v) { return Math.round(v * c.getResources().getDisplayMetrics().density); }

    static LinearLayout box(Context c, int orientation) {
        LinearLayout l = new LinearLayout(c);
        l.setOrientation(orientation);
        return l;
    }

    static TextView text(Context c, String value, String color, int sp) {
        TextView t = new TextView(c);
        t.setText(value);
        t.setTextColor(Color.parseColor(color));
        t.setTextSize(sp);
        return t;
    }

    static void card(View v, boolean active) {
        GradientDrawable d = new GradientDrawable();
        d.setColor(Color.parseColor(active ? "#0F3A55" : "#0A1628"));
        d.setCornerRadius(dp(v.getContext(), 12));
        d.setStroke(dp(v.getContext(), active ? 2 : 1), Color.parseColor(active ? CYAN : "#17405A"));
        v.setBackground(d);
    }

    static TextView button(Context c, String label, boolean primary, View.OnClickListener action) {
        TextView t = text(c, label, primary ? "#04121F" : WHITE, 14);
        t.setGravity(Gravity.CENTER);
        t.setPadding(dp(c, 16), dp(c, 10), dp(c, 16), dp(c, 10));
        card(t, false);
        if (primary) ((GradientDrawable) t.getBackground()).setColor(Color.parseColor(CYAN));
        t.setOnClickListener(action);
        return t;
    }

    static LinearLayout.LayoutParams gap(Context c, int width, int height) {
        LinearLayout.LayoutParams p = new LinearLayout.LayoutParams(width, height);
        p.topMargin = dp(c, 6);
        return p;
    }
}
''')

jwrite('VersionsFragment', r'''import android.app.AlertDialog;
import android.os.Bundle;
import android.view.Gravity;
import android.view.LayoutInflater;
import android.view.Menu;
import android.view.View;
import android.view.ViewGroup;
import android.widget.*;
import androidx.fragment.app.Fragment;
import java.io.File;
import java.util.List;
import git.artdeell.mojo.MojoApplication;
import git.artdeell.mojo.Tools;
import git.artdeell.mojo.instances.DisplayInstance;
import git.artdeell.mojo.instances.Instance;
import git.artdeell.mojo.instances.Instances;

public class VersionsFragment extends Fragment {
    public static final String TAG = "VersionsFragment";
    private LinearLayout list;

    @Override
    public View onCreateView(LayoutInflater inflater, ViewGroup parent, Bundle state) {
        android.content.Context c = requireContext();
        int pad = Ui.dp(c, 8);
        LinearLayout root = Ui.box(c, LinearLayout.HORIZONTAL);
        root.setBackgroundColor(0xFF050C17);
        root.setPadding(pad, pad, pad, pad);

        LinearLayout left = Ui.box(c, LinearLayout.VERTICAL);
        LinearLayout head = Ui.box(c, LinearLayout.HORIZONTAL);
        head.setGravity(Gravity.CENTER_VERTICAL);
        head.setPadding(pad, pad, pad, pad);
        Ui.card(head, false);
        head.addView(Ui.text(c, "Version Management", Ui.WHITE, 18), new LinearLayout.LayoutParams(0, -2, 1));
        head.addView(Ui.button(c, "Install new version", true, v ->
                Tools.swapFragment(requireActivity(), VersionPickFragment.class, VersionPickFragment.TAG, null)));
        left.addView(head);
        ScrollView scroll = new ScrollView(c);
        list = Ui.box(c, LinearLayout.VERTICAL);
        scroll.addView(list);
        left.addView(scroll, Ui.gap(c, -1, -1));
        root.addView(left, new LinearLayout.LayoutParams(0, -1, 65));

        LinearLayout right = Ui.box(c, LinearLayout.VERTICAL);
        right.setPadding(pad, pad, pad, pad);
        Ui.card(right, false);
        right.addView(Ui.text(c, "Game Path", Ui.WHITE, 16));
        TextView path = Ui.text(c, "Default Path\n" + Tools.DIR_GAME_HOME, Ui.GREY, 12);
        path.setPadding(pad, pad, pad, pad);
        Ui.card(path, true);
        path.setOnClickListener(v -> browse(new File(Tools.DIR_GAME_HOME)));
        right.addView(path, Ui.gap(c, -1, -2));
        right.addView(new View(c), new LinearLayout.LayoutParams(-1, 0, 1));
        right.addView(Ui.button(c, "Refresh", false, v -> show()), Ui.gap(c, -1, -2));
        right.addView(Ui.button(c, "Return", false, v -> Tools.removeCurrentFragment(requireActivity())), Ui.gap(c, -1, -2));
        LinearLayout.LayoutParams rp = new LinearLayout.LayoutParams(0, -1, 35);
        rp.leftMargin = pad;
        root.addView(right, rp);
        show();
        return root;
    }

    private void show() {
        list.removeAllViews();
        android.content.Context c = requireContext();
        try {
            Instances instances = Instances.loadDisplay();
            for (int i = 0; i < instances.list.size(); i++) {
                DisplayInstance item = instances.list.get(i);
                boolean selected = i == instances.selectedIndex;
                LinearLayout row = Ui.box(c, LinearLayout.HORIZONTAL);
                row.setGravity(Gravity.CENTER_VERTICAL);
                row.setPadding(Ui.dp(c, 8), Ui.dp(c, 6), Ui.dp(c, 8), Ui.dp(c, 6));
                Ui.card(row, selected);
                RadioButton radio = new RadioButton(c);
                radio.setChecked(selected);
                radio.setClickable(false);
                row.addView(radio);
                LinearLayout info = Ui.box(c, LinearLayout.VERTICAL);
                String name = item.name == null || item.name.isEmpty() ? String.valueOf(item.versionId) : item.name;
                info.addView(Ui.text(c, name, Ui.WHITE, 16));
                info.addView(Ui.text(c, item.versionId == null ? "Waiting for installer" : item.versionId, Ui.CYAN, 11));
                row.addView(info, new LinearLayout.LayoutParams(0, -2, 1));
                if (selected) row.addView(Ui.text(c, "SELECTED", Ui.CYAN, 11));
                TextView more = Ui.text(c, "\u22EF", Ui.WHITE, 22);
                more.setGravity(Gravity.CENTER);
                more.setOnClickListener(v -> menu(v, item, name));
                row.addView(more, new LinearLayout.LayoutParams(Ui.dp(c, 48), Ui.dp(c, 44)));
                row.setOnClickListener(v -> {
                    Instances.setSelectedInstance(item);
                    show();
                });
                list.addView(row, Ui.gap(c, -1, -2));
            }
        } catch (Exception e) {
            Tools.showError(c, e);
        }
    }

    private void menu(View anchor, DisplayInstance item, String name) {
        PopupMenu popup = new PopupMenu(requireContext(), anchor);
        String[] actions = {"Open this directory", "Game Path Folder", "Rename Version", "Copy Version", "Delete Version"};
        for (int i = 0; i < actions.length; i++) popup.getMenu().add(Menu.NONE, i, i, actions[i]);
        popup.setOnMenuItemClickListener(m -> {
            Instance instance = find(item);
            if (instance == null) return true;
            switch (m.getItemId()) {
                case 0: browse(instance.getGameDirectory()); break;
                case 1: browse(new File(Tools.DIR_GAME_HOME)); break;
                case 2: rename(instance, name); break;
                case 3: copy(instance, name); break;
                default: delete(instance, name);
            }
            return true;
        });
        popup.show();
    }

    private Instance find(DisplayInstance item) {
        try {
            List<Instance> all = Instances.loadAllInstances();
            for (Instance i : all) if (i.getRoot().equals(item.getRoot())) return i;
        } catch (Exception e) {
            Tools.showError(requireContext(), e);
        }
        return null;
    }

    private void browse(File dir) {
        if (!dir.isDirectory() && !dir.mkdirs()) {
            Toast.makeText(requireContext(), "Cannot open this folder", Toast.LENGTH_SHORT).show();
            return;
        }
        Bundle args = new Bundle();
        args.putString("dir", dir.getAbsolutePath());
        Tools.swapFragment(requireActivity(), FileManagerFragment.class, FileManagerFragment.TAG, args);
    }

    private void rename(Instance instance, String name) {
        EditText input = new EditText(requireContext());
        input.setSingleLine(true);
        input.setText(name);
        new AlertDialog.Builder(requireContext()).setTitle("Rename Version").setView(input)
                .setNegativeButton(android.R.string.cancel, null)
                .setPositiveButton(android.R.string.ok, (d, w) -> {
                    instance.name = input.getText().toString().trim();
                    instance.maybeWrite();
                    show();
                }).show();
    }

    private void copy(Instance source, String name) {
        Toast.makeText(requireContext(), "Copying...", Toast.LENGTH_SHORT).show();
        MojoApplication.sExecutorService.execute(() -> {
            try {
                Instance target = Instances.createInstance(i -> {
                    i.name = name + " copy";
                    i.versionId = source.versionId;
                    i.icon = source.icon;
                    i.installer = source.installer;
                    i.renderer = source.renderer;
                    i.jvmArgs = source.jvmArgs;
                    i.argsMode = source.argsMode;
                    i.selectedRuntime = source.selectedRuntime;
                    i.controlLayout = source.controlLayout;
                    i.sharedData = source.sharedData;
                }, null);
                org.apache.commons.io.FileUtils.copyDirectory(source.getRoot(), target.getRoot(),
                        f -> !f.getName().equals("mojo_instance.json"));
                Tools.runOnUiThread(() -> { if (getView() != null) show(); });
            } catch (Exception e) {
                Tools.showErrorRemote(e);
            }
        });
    }

    private void delete(Instance instance, String name) {
        new AlertDialog.Builder(requireContext()).setTitle("Delete " + name + "?")
                .setMessage("This version and its own worlds and mods will be removed.")
                .setNegativeButton(android.R.string.cancel, null)
                .setPositiveButton("Delete", (d, w) -> {
                    try {
                        Instances.removeInstance(instance);
                    } catch (Exception e) {
                        Tools.showError(requireContext(), e);
                    }
                    show();
                }).show();
    }
}
''')

jwrite('VersionPickFragment', r'''import android.os.Bundle;
import android.text.Editable;
import android.text.TextWatcher;
import android.view.Gravity;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.*;
import androidx.fragment.app.Fragment;
import java.util.*;
import git.artdeell.mojo.JVersionList;
import git.artdeell.mojo.Tools;
import git.artdeell.mojo.extra.ExtraConstants;
import git.artdeell.mojo.extra.ExtraCore;
import git.artdeell.mojo.tasks.AsyncVersionList;

public class VersionPickFragment extends Fragment {
    public static final String TAG = "VersionPickFragment";
    private final String[] labels = {"RELEASE", "SNAPSHOT", "BETA", "ALPHA"};
    private final String[] types = {"release", "snapshot", "old_beta", "old_alpha"};
    private final List<JVersionList.Version> shown = new ArrayList<>();
    private final TextView[] tabs = new TextView[4];
    private JVersionList versions;
    private BaseAdapter adapter;
    private TextView status;
    private String query = "";
    private int tab;

    @Override
    public View onCreateView(LayoutInflater inflater, ViewGroup parent, Bundle state) {
        android.content.Context c = requireContext();
        int pad = Ui.dp(c, 8);
        query = "";
        LinearLayout root = Ui.box(c, LinearLayout.HORIZONTAL);
        root.setBackgroundColor(0xFF050C17);
        root.setPadding(pad, pad, pad, pad);
        LinearLayout left = Ui.box(c, LinearLayout.VERTICAL);
        LinearLayout tabBar = Ui.box(c, LinearLayout.HORIZONTAL);
        for (int i = 0; i < labels.length; i++) {
            int index = i;
            tabs[i] = Ui.button(c, labels[i], false, v -> { tab = index; refresh(); });
            tabBar.addView(tabs[i], new LinearLayout.LayoutParams(0, -2, 1));
        }
        left.addView(tabBar);
        status = Ui.text(c, "Loading...", Ui.CYAN, 13);
        left.addView(status);
        ListView list = new ListView(c);
        list.setDivider(null);
        list.setDividerHeight(Ui.dp(c, 6));
        adapter = new BaseAdapter() {
            public int getCount() { return shown.size(); }
            public Object getItem(int i) { return shown.get(i); }
            public long getItemId(int i) { return i; }
            public View getView(int i, View old, ViewGroup p) {
                JVersionList.Version v = shown.get(i);
                LinearLayout row = Ui.box(c, LinearLayout.VERTICAL);
                row.setPadding(Ui.dp(c, 14), pad, pad, pad);
                Ui.card(row, false);
                row.addView(Ui.text(c, v.id, Ui.WHITE, 15));
                String date = v.releaseTime == null || v.releaseTime.length() < 19 ? ""
                        : v.releaseTime.substring(0, 19).replace('T', ' ');
                row.addView(Ui.text(c, date, Ui.GREY, 11));
                return row;
            }
        };
        list.setAdapter(adapter);
        list.setOnItemClickListener((a, v, i, id) -> {
            Bundle args = new Bundle();
            args.putString("version", shown.get(i).id);
            Tools.swapFragment(requireActivity(), LoaderPickFragment.class, LoaderPickFragment.TAG, args);
        });
        left.addView(list, new LinearLayout.LayoutParams(-1, 0, 1));
        root.addView(left, new LinearLayout.LayoutParams(0, -1, 68));

        LinearLayout right = Ui.box(c, LinearLayout.VERTICAL);
        right.setPadding(pad, 0, 0, 0);
        EditText search = new EditText(c);
        search.setHint("Search");
        search.setSingleLine(true);
        search.setTextColor(0xFFFFFFFF);
        search.setHintTextColor(0xFFA9B8D0);
        search.addTextChangedListener(new TextWatcher() {
            public void beforeTextChanged(CharSequence s, int a, int b, int n) {}
            public void onTextChanged(CharSequence s, int a, int b, int n) {}
            public void afterTextChanged(Editable s) {
                query = s.toString().trim().toLowerCase(Locale.ROOT);
                refresh();
            }
        });
        right.addView(search);
        right.addView(new View(c), new LinearLayout.LayoutParams(-1, 0, 1));
        right.addView(Ui.button(c, "Return", false, v -> Tools.removeCurrentFragment(requireActivity())),
                new LinearLayout.LayoutParams(-1, -2));
        root.addView(right, new LinearLayout.LayoutParams(0, -1, 32));

        versions = (JVersionList) ExtraCore.getValue(ExtraConstants.RELEASE_TABLE);
        refresh();
        if (versions == null) new AsyncVersionList().getVersionList(result -> Tools.runOnUiThread(() -> {
            versions = result;
            if (result != null) ExtraCore.setValue(ExtraConstants.RELEASE_TABLE, result);
            if (getView() == null) return;
            refresh();
            if (result == null) status.setText("Could not load the version list");
        }));
        return root;
    }

    private void refresh() {
        for (int i = 0; i < tabs.length; i++) Ui.card(tabs[i], i == tab);
        shown.clear();
        if (versions != null && versions.versions != null) {
            for (JVersionList.Version v : versions.versions)
                if (types[tab].equals(v.type) && v.id.toLowerCase(Locale.ROOT).contains(query)) shown.add(v);
            status.setText(shown.isEmpty() ? "Nothing found" : "");
        }
        adapter.notifyDataSetChanged();
    }
}
''')

jwrite('LoaderPickFragment', r'''import android.app.AlertDialog;
import android.os.Bundle;
import android.view.Gravity;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.*;
import androidx.fragment.app.Fragment;
import com.kdt.mcgui.ProgressLayout;
import org.json.JSONArray;
import org.json.JSONObject;
import java.io.File;
import java.io.IOException;
import java.net.URLEncoder;
import java.util.*;
import git.artdeell.mojo.MojoApplication;
import git.artdeell.mojo.Tools;
import git.artdeell.mojo.instances.Instance;
import git.artdeell.mojo.instances.InstanceInstaller;
import git.artdeell.mojo.instances.Instances;
import git.artdeell.mojo.modding.fabric.FabricVersion;
import git.artdeell.mojo.modding.fabric.FabriclikeUtils;
import git.artdeell.mojo.modding.forge.ForgelikeUtils;
import git.artdeell.mojo.modding.optifine.OptiFineDownloadTask;
import git.artdeell.mojo.modding.optifine.OptiFineUtils;
import git.artdeell.mojo.tasks.mojson.MoJsonDownloader;
import git.artdeell.mojo.tasks.mojson.MoJsonExtras;
import git.artdeell.mojo.utils.DownloadUtils;

public class LoaderPickFragment extends Fragment {
    public static final String TAG = "LoaderPickFragment";
    private static final int OPTIFINE = 0, FORGE = 1, NEOFORGE = 2, FABRIC = 3, FABRIC_API = 4, QUILT = 5, QSL = 6;
    private final String[] names = {"OptiFine", "Forge", "NeoForge", "Fabric", "Fabric API", "Quilt", "QSL"};
    private final String[] labels = new String[7];
    private final Object[] picked = new Object[7];
    private final TextView[] states = new TextView[7];
    private String mc;

    private static class Choice {
        final String label;
        final Object value;
        Choice(String label, Object value) { this.label = label; this.value = value; }
    }

    @Override
    public View onCreateView(LayoutInflater inflater, ViewGroup parent, Bundle state) {
        android.content.Context c = requireContext();
        mc = requireArguments().getString("version");
        int pad = Ui.dp(c, 8);
        LinearLayout root = Ui.box(c, LinearLayout.VERTICAL);
        root.setPadding(pad, pad, pad, pad);
        LinearLayout head = Ui.box(c, LinearLayout.HORIZONTAL);
        head.setGravity(Gravity.CENTER_VERTICAL);
        head.setPadding(pad, pad, pad, pad);
        Ui.card(head, false);
        head.addView(Ui.button(c, "\u2039", false, v -> Tools.removeCurrentFragment(requireActivity())));
        TextView label = Ui.text(c, "Name", Ui.GREY, 14);
        label.setPadding(pad, 0, pad, 0);
        head.addView(label);
        EditText name = new EditText(c);
        name.setSingleLine(true);
        name.setText(mc);
        name.setTextColor(0xFFFFFFFF);
        head.addView(name, new LinearLayout.LayoutParams(0, -2, 1));
        ImageButton download = new ImageButton(c);
        download.setImageResource(git.artdeell.mojo.R.drawable.ic_px_file_dl);
        download.setBackgroundColor(0);
        download.setContentDescription("Install");
        download.setOnClickListener(v -> install(name.getText().toString().trim()));
        head.addView(download, new LinearLayout.LayoutParams(Ui.dp(c, 48), Ui.dp(c, 44)));
        root.addView(head);

        int[][] rows = {{OPTIFINE, FORGE}, {NEOFORGE}, {FABRIC, FABRIC_API}, {QUILT, QSL}};
        for (int[] ids : rows) {
            LinearLayout row = Ui.box(c, LinearLayout.HORIZONTAL);
            for (int id : ids) {
                LinearLayout card = Ui.box(c, LinearLayout.HORIZONTAL);
                card.setPadding(Ui.dp(c, 14), Ui.dp(c, 14), Ui.dp(c, 14), Ui.dp(c, 14));
                Ui.card(card, false);
                card.addView(Ui.text(c, names[id], Ui.WHITE, 14), new LinearLayout.LayoutParams(0, -2, 1));
                states[id] = Ui.text(c, "", Ui.GREY, 13);
                card.addView(states[id]);
                card.setOnClickListener(v -> choose(id));
                LinearLayout.LayoutParams p = new LinearLayout.LayoutParams(0, -2, 1);
                p.setMargins(0, 0, pad / 2, 0);
                row.addView(card, p);
            }
            root.addView(row, Ui.gap(c, -1, -2));
        }
        paint();
        ScrollView scroll = new ScrollView(c);
        scroll.setBackgroundColor(0xFF050C17);
        scroll.addView(root);
        return scroll;
    }

    private void paint() {
        for (int i = 0; i < 7; i++)
            states[i].setText((picked[i] == null ? "Do not install" : labels[i]) + "  \u203A");
    }

    private void toast(String s) {
        if (getContext() != null) Toast.makeText(getContext(), s, Toast.LENGTH_LONG).show();
    }

    private void choose(int id) {
        if (id == FABRIC_API && picked[FABRIC] == null) { toast("Select Fabric first"); return; }
        if (id == QSL && picked[QUILT] == null) { toast("Select Quilt first"); return; }
        toast("Loading " + names[id] + " versions...");
        MojoApplication.sExecutorService.execute(() -> {
            try {
                List<Choice> found = load(id);
                Tools.runOnUiThread(() -> {
                    if (getView() == null) return;
                    if (found.isEmpty()) { toast("No " + names[id] + " for " + mc); return; }
                    String[] items = new String[found.size() + 1];
                    items[0] = "Do not install";
                    for (int i = 0; i < found.size(); i++) items[i + 1] = found.get(i).label;
                    new AlertDialog.Builder(requireContext()).setTitle(names[id])
                            .setItems(items, (d, which) -> select(id, which == 0 ? null : found.get(which - 1))).show();
                });
            } catch (Exception e) {
                Tools.showErrorRemote(e);
            }
        });
    }

    private void select(int id, Choice choice) {
        if (choice != null && id != FABRIC_API && id != QSL)
            Arrays.fill(picked, null);
        picked[id] = choice == null ? null : choice.value;
        labels[id] = choice == null ? null : choice.label;
        if (picked[FABRIC] == null) picked[FABRIC_API] = null;
        if (picked[QUILT] == null) picked[QSL] = null;
        paint();
    }

    private List<Choice> load(int id) throws Exception {
        List<Choice> out = new ArrayList<>();
        if (id == FABRIC || id == QUILT) {
            FabriclikeUtils utils = id == FABRIC ? FabriclikeUtils.FABRIC_UTILS : FabriclikeUtils.QUILT_UTILS;
            FabricVersion[] loaders = utils.downloadLoaderVersions(mc);
            if (loaders != null) for (FabricVersion v : loaders) out.add(new Choice(v.version, v.version));
        } else if (id == FORGE || id == NEOFORGE) {
            ForgelikeUtils utils = id == FORGE ? ForgelikeUtils.FORGE_UTILS : ForgelikeUtils.NEOFORGE_UTILS;
            List<String> all = utils.downloadVersions();
            if (all == null) return out;
            for (String v : all) {
                if (utils.shouldSkipVersion(v)) continue;
                boolean match;
                if (id == NEOFORGE && !mc.startsWith("1.")) {
                    // 26.x: NeoForge version starts with the game version itself
                    match = v.startsWith(mc + (mc.split("\\.").length == 2 ? ".0." : "."));
                } else {
                    match = mc.equals(utils.processVersionString(v));
                }
                if (match) out.add(new Choice(v, v));
            }
            if (id == NEOFORGE) Collections.reverse(out);
        } else if (id == OPTIFINE) {
            OptiFineUtils.OptiFineVersions all = OptiFineUtils.downloadOptiFineVersions();
            if (all == null) return out;
            for (List<OptiFineUtils.OptiFineVersion> group : all.optifineVersions)
                for (OptiFineUtils.OptiFineVersion v : group)
                    if (("Minecraft " + mc).equals(v.gameVersion)) out.add(new Choice(v.versionName, v));
        } else {
            String url = "https://api.modrinth.com/v2/project/" + (id == FABRIC_API ? "fabric-api" : "qsl")
                    + "/version?game_versions=" + URLEncoder.encode("[\"" + mc + "\"]", "UTF-8");
            JSONArray all = new JSONArray(DownloadUtils.downloadString(url));
            for (int i = 0; i < all.length(); i++) {
                JSONObject v = all.getJSONObject(i);
                out.add(new Choice(v.getString("version_number"), v));
            }
        }
        return out;
    }

    private static void addMod(Instance instance, JSONObject version) throws Exception {
        JSONArray files = version.getJSONArray("files");
        JSONObject file = files.getJSONObject(0);
        for (int i = 0; i < files.length(); i++)
            if (files.getJSONObject(i).optBoolean("primary")) file = files.getJSONObject(i);
        File mods = new File(instance.getGameDirectory(), "mods");
        if (!mods.isDirectory() && !mods.mkdirs()) throw new IOException("cannot create mods folder");
        File out = new File(mods, new File(file.getString("filename")).getName());
        DownloadUtils.downloadFile(file.getString("url"), out);
    }

    private void install(String name) {
        if (!ProgressLayout.ensureNoOngoingTasks(requireContext())) return;
        android.content.res.AssetManager assets = requireContext().getApplicationContext().getAssets();
        Object[] choice = picked.clone();
        String title = name.isEmpty() ? mc : name;
        toast("Installing " + title + "...");
        ProgressLayout.setProgress(ProgressLayout.INSTALL_MODPACK, 0);
        MojoApplication.sExecutorService.execute(() -> {
            try {
                String versionId = mc, icon = null;
                InstanceInstaller installer = null;
                if (choice[FABRIC] != null || choice[QUILT] != null) {
                    boolean fabric = choice[FABRIC] != null;
                    FabriclikeUtils utils = fabric ? FabriclikeUtils.FABRIC_UTILS : FabriclikeUtils.QUILT_UTILS;
                    versionId = utils.install(mc, (String) choice[fabric ? FABRIC : QUILT]);
                    if (versionId == null) throw new IOException("Cannot read loader metadata");
                    icon = utils.getIconName();
                } else if (choice[FORGE] != null || choice[NEOFORGE] != null) {
                    boolean forge = choice[FORGE] != null;
                    ForgelikeUtils utils = forge ? ForgelikeUtils.FORGE_UTILS : ForgelikeUtils.NEOFORGE_UTILS;
                    installer = utils.createInstaller((String) choice[forge ? FORGE : NEOFORGE]);
                    icon = utils.getIconName();
                } else if (choice[OPTIFINE] != null) {
                    OptiFineUtils.OptiFineVersion v = (OptiFineUtils.OptiFineVersion) choice[OPTIFINE];
                    new OptiFineDownloadTask(v).prepareForInstall();
                    installer = OptiFineUtils.createInstaller(v);
                }
                String id = installer == null ? versionId : null, image = icon;
                InstanceInstaller run = installer;
                Instance instance = Instances.createInstance(i -> {
                    i.name = title;
                    i.versionId = id;
                    i.icon = image;
                    i.installer = run;
                }, null);
                if (choice[FABRIC_API] != null) addMod(instance, (JSONObject) choice[FABRIC_API]);
                if (choice[QSL] != null) addMod(instance, (JSONObject) choice[QSL]);
                Instances.setSelectedInstance(instance);
                ProgressLayout.clearProgress(ProgressLayout.INSTALL_MODPACK);
                if (run != null) {
                    run.start();
                } else {
                    new MoJsonDownloader().start(assets, MoJsonExtras.getListedVersion(id), id,
                            new MoJsonExtras.DoneListener() {
                                public void onDownloadDone(File[] classpath) {}
                                public void onDownloadFailed(Throwable t) { Tools.showErrorRemote(t); }
                            });
                }
                Tools.runOnUiThread(() -> {
                    if (getActivity() != null && !getParentFragmentManager().isStateSaved())
                        Tools.backToMainMenu(getActivity());
                });
            } catch (Exception e) {
                ProgressLayout.clearProgress(ProgressLayout.INSTALL_MODPACK);
                Tools.showErrorRemote(e);
            }
        });
    }
}
''')

di = root/'java/git/artdeell/mojo/instances/DisplayInstance.java'
di.write_text(sub(di.read_text(), '    protected DisplayInstance() {', '    public File getRoot() {\n        return mInstanceRoot;\n    }\n\n    protected DisplayInstance() {'))
fm = root/'java/git/artdeell/mojo/fragments/FileManagerFragment.java'
fm.write_text(sub(fm.read_text(), 'if (current == null) current = new File(Tools.DIR_GAME_HOME);',
    'if (current == null) current = new File(getArguments() != null\n                ? getArguments().getString("dir", Tools.DIR_GAME_HOME) : Tools.DIR_GAME_HOME);'))
m.write_text(sub(m.read_text(), 'mEditProfileButton.setOnClickListener(v -> mVersionSpinner.openProfileEditor(requireActivity()));',
    'mEditProfileButton.setOnClickListener(v -> mVersionSpinner.openProfileEditor(requireActivity()));\n        mVersionSpinner.setOnClickListener(v ->\n                Tools.swapFragment(requireActivity(), VersionsFragment.class, VersionsFragment.TAG, null));'))
print('version flow added')

# ---- custom renderer import + new Edit Version page ----
J = 'java/git/artdeell/mojo/'
def patch(path, old, new):
    p = root/(J + path); p.write_text(sub(p.read_text(), old, new))

write(J + 'game/renderer/impl/CustomRenderSpec.java', r'''package git.artdeell.mojo.game.renderer.impl;

import android.content.Context;
import org.json.JSONObject;
import java.io.File;
import java.util.ArrayList;
import java.util.List;
import git.artdeell.mojo.MojoExec;
import git.artdeell.mojo.R;
import git.artdeell.mojo.Tools;

/** A user imported renderer. Files live in private storage, one folder per renderer. */
public class CustomRenderSpec extends GLESRenderSpec {
    public static final String PREFIX = "custom:";
    private final File dir;
    private final String title, main;
    private final int gles;

    private CustomRenderSpec(File dir, String title, String main, int gles) {
        this.dir = dir;
        this.title = title;
        this.main = main;
        this.gles = gles;
    }

    public static File home() { return new File(Tools.DIR_DATA, "custom_renderers"); }

    public static CustomRenderSpec find(String tag) {
        if (tag == null || !tag.startsWith(PREFIX)) return null;
        File dir = new File(home(), tag.substring(PREFIX.length()));
        try {
            JSONObject o = new JSONObject(Tools.read(new File(dir, "info.json").getAbsolutePath()));
            CustomRenderSpec spec = new CustomRenderSpec(dir, o.getString("name"), o.getString("library"), o.getInt("gles"));
            return new File(dir, spec.main).isFile() ? spec : null;
        } catch (Exception e) {
            return null;
        }
    }

    public static List<CustomRenderSpec> all() {
        List<CustomRenderSpec> out = new ArrayList<>();
        File[] dirs = home().listFiles();
        if (dirs != null) for (File d : dirs) {
            CustomRenderSpec spec = find(PREFIX + d.getName());
            if (spec != null) out.add(spec);
        }
        return out;
    }

    public File directory() { return dir; }
    public boolean compatibleDevice(Context context) { return true; }
    public String name() { return title; }
    public int displayName() { return R.string.mcl_setting_renderer_gles2_4; }
    public String tag() { return PREFIX + dir.getName(); }
    public String library() { return new File(dir, main).getAbsolutePath(); }
    public String librarySearchPath() { return dir.getAbsolutePath(); }
    protected int glesVersion() { return gles; }

    @Override
    public boolean setupRenderer() {
        return MojoExec.prepareEgl(library(), true, true, gles);
    }
}
''')
mojo_exec = next((root/J).rglob('CustomRenderSpec.java')).parent/'MesaRenderSpec.java'
imp = re.search(r'import ([\w.]+\.MojoExec);', mojo_exec.read_text()).group(1)
patch('game/renderer/impl/CustomRenderSpec.java', 'import git.artdeell.mojo.MojoExec;', f'import {imp};')

patch('game/renderer/GameRenderer.java', '            default:\n                Log.e(TAG, "Unknown renderer " + renderer);\n                return null;',
    '            default:\n                RenderSpec custom = git.artdeell.mojo.game.renderer.impl.CustomRenderSpec.find(renderer);\n                if (custom == null) Log.e(TAG, "Unknown renderer " + renderer);\n                return custom;')
patch('game/renderer/RendererCache.java', '        rendererIds.trimToSize();', '''        for (git.artdeell.mojo.game.renderer.impl.CustomRenderSpec c :
                git.artdeell.mojo.game.renderer.impl.CustomRenderSpec.all()) {
            rendererIds.add(c.tag());
            rendererNames.add(c.name() + " (imported)");
        }
        rendererIds.trimToSize();''')
patch('game/renderer/RendererCache.java', '        sCompatibleRenderers.rendererIds.clear();', '        if (sCompatibleRenderers == null) return;\n        sCompatibleRenderers.rendererIds.clear();')

lp = 'fragments/LoaderPickFragment.java'
patch(lp, 'private static final int OPTIFINE', 'static final int OPTIFINE')
patch(lp, 'private static class Choice', 'static class Choice')
patch(lp, 'List<Choice> found = load(id);', 'List<Choice> found = load(id, mc);')
patch(lp, 'private List<Choice> load(int id) throws Exception {', 'static List<Choice> load(int id, String mc) throws Exception {')

jwrite('EditVersionFragment', r'''import android.app.AlertDialog;
import android.graphics.Bitmap;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.view.Gravity;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.*;
import androidx.activity.result.ActivityResultLauncher;
import androidx.activity.result.contract.ActivityResultContracts;
import androidx.fragment.app.Fragment;
import org.json.JSONObject;
import java.io.*;
import java.util.*;
import java.util.zip.ZipEntry;
import java.util.zip.ZipFile;
import git.artdeell.mojo.JVersionList;
import git.artdeell.mojo.MojoApplication;
import git.artdeell.mojo.R;
import git.artdeell.mojo.Tools;
import git.artdeell.mojo.extra.ExtraConstants;
import git.artdeell.mojo.extra.ExtraCore;
import git.artdeell.mojo.game.renderer.RendererCache;
import git.artdeell.mojo.game.renderer.impl.CustomRenderSpec;
import git.artdeell.mojo.instances.Instance;
import git.artdeell.mojo.instances.InstanceIconProvider;
import git.artdeell.mojo.instances.InstanceInstaller;
import git.artdeell.mojo.instances.Instances;
import git.artdeell.mojo.modding.fabric.FabriclikeUtils;
import git.artdeell.mojo.modding.forge.ForgelikeUtils;
import git.artdeell.mojo.modding.optifine.OptiFineDownloadTask;
import git.artdeell.mojo.modding.optifine.OptiFineUtils;
import git.artdeell.mojo.multirt.MultiRTUtils;
import git.artdeell.mojo.multirt.RTSpinnerAdapter;
import git.artdeell.mojo.multirt.Runtime;
import git.artdeell.mojo.utils.CropperUtils;

public class EditVersionFragment extends Fragment implements CropperUtils.CropperReceiver {
    public static final String TAG = "EditVersionFragment";
    private static final String[] TYPES = {"Vanilla", "Snapshot", "Beta", "Alpha", "OptiFine", "Forge", "NeoForge", "Fabric", "Quilt"};

    // unsaved values, kept while the control map picker is open
    private Instance instance;
    private String name, version, control, jvmArgs, runtime, renderer;
    private boolean shared, versionChanged;
    private InstanceInstaller installer;
    private String loaderIcon;

    private EditText nameView, argsView;
    private TextView versionView, controlView;
    private Switch sharedView;
    private Spinner runtimeView, rendererView;
    private ImageView iconView;
    private List<String> rendererIds;
    private int iconSize = 128;

    private final ActivityResultLauncher<?> cropper = CropperUtils.registerCropper(this, this);
    private final ActivityResultLauncher<String> picker = registerForActivityResult(
            new ActivityResultContracts.GetContent(), this::importRenderer);

    @Override
    public View onCreateView(LayoutInflater inflater, ViewGroup parent, Bundle state) {
        android.content.Context c = requireContext();
        int pad = Ui.dp(c, 8);
        if (instance == null) load();
        String picked = (String) ExtraCore.consumeValue(ExtraConstants.FILE_SELECTOR);
        if (picked != null) control = picked;

        LinearLayout root = Ui.box(c, LinearLayout.VERTICAL);
        root.setBackgroundColor(0xFF050C17);
        root.setPadding(pad, pad, pad, pad);
        if (instance == null) {
            root.addView(Ui.text(c, "No version selected", Ui.WHITE, 16));
            return root;
        }

        LinearLayout head = Ui.box(c, LinearLayout.HORIZONTAL);
        head.setGravity(Gravity.CENTER_VERTICAL);
        head.setPadding(pad, pad, pad, pad);
        Ui.card(head, false);
        iconView = new ImageView(c);
        iconView.setImageDrawable(InstanceIconProvider.fetchIcon(getResources(), instance));
        iconView.setOnClickListener(v -> {
            iconSize = Math.max(v.getWidth(), v.getHeight());
            CropperUtils.startCropper(cropper);
        });
        head.addView(iconView, new LinearLayout.LayoutParams(Ui.dp(c, 40), Ui.dp(c, 40)));
        TextView title = Ui.text(c, "Edit Version", Ui.WHITE, 18);
        title.setPadding(pad, 0, 0, 0);
        head.addView(title, new LinearLayout.LayoutParams(0, -2, 1));
        head.addView(Ui.button(c, "Return", false, v -> Tools.removeCurrentFragment(requireActivity())));
        LinearLayout.LayoutParams saveParams = new LinearLayout.LayoutParams(-2, -2);
        saveParams.leftMargin = pad;
        head.addView(Ui.button(c, "Save", true, v -> save()), saveParams);
        root.addView(head);

        LinearLayout columns = Ui.box(c, LinearLayout.HORIZONTAL);
        LinearLayout left = Ui.box(c, LinearLayout.VERTICAL);
        LinearLayout right = Ui.box(c, LinearLayout.VERTICAL);

        LinearLayout section = section(left, "Name");
        nameView = input(name, "Version name");
        section.addView(nameView);

        section = section(left, "Version  (type, then version)");
        versionView = Ui.text(c, "", Ui.WHITE, 15);
        section.addView(row(versionView, Ui.button(c, "Select", true, v -> pickType())));
        paintVersion();

        section = section(left, "Default controlmap");
        controlView = Ui.text(c, control.isEmpty() ? "(Use global default)" : control, Ui.WHITE, 14);
        LinearLayout controlRow = row(controlView, Ui.button(c, "Select", false, v -> {
            keep();
            Bundle args = new Bundle();
            args.putBoolean(FileSelectorFragment.BUNDLE_SELECT_FOLDER, false);
            args.putString(FileSelectorFragment.BUNDLE_ROOT_PATH, Tools.CTRLMAP_PATH);
            Tools.swapFragment(requireActivity(), FileSelectorFragment.class, FileSelectorFragment.TAG, args);
        }));
        controlRow.addView(Ui.button(c, "Default", false, v -> {
            control = "";
            controlView.setText("(Use global default)");
        }));
        section.addView(controlRow);

        section = section(left, "Game data");
        sharedView = new Switch(c);
        sharedView.setText("Store game data in the shared directory");
        sharedView.setTextColor(0xFFFFFFFF);
        sharedView.setChecked(shared);
        section.addView(sharedView);
        section.addView(Ui.text(c, "Changing this changes which worlds and mods this version sees.", Ui.GREY, 11));

        section = section(right, "Renderer");
        rendererView = new Spinner(c);
        section.addView(rendererView);
        LinearLayout buttons = Ui.box(c, LinearLayout.HORIZONTAL);
        buttons.addView(Ui.button(c, "Import renderer", true, v -> warnImport()), new LinearLayout.LayoutParams(0, -2, 1));
        buttons.addView(Ui.button(c, "Remove imported", false, v -> removeRenderer()), new LinearLayout.LayoutParams(0, -2, 1));
        section.addView(buttons);
        fillRenderers();

        section = section(right, "Java runtime");
        runtimeView = new Spinner(c);
        List<Runtime> runtimes = MultiRTUtils.getRuntimes();
        runtimeView.setAdapter(new RTSpinnerAdapter(c, runtimes));
        int index = runtime == null ? -1 : runtimes.indexOf(new Runtime(runtime));
        runtimeView.setSelection(index < 0 ? runtimes.size() - 1 : index);
        section.addView(runtimeView);

        section = section(right, "JVM arguments");
        argsView = input(jvmArgs, "(Use global default)");
        section.addView(argsView);

        columns.addView(left, new LinearLayout.LayoutParams(0, -2, 1));
        LinearLayout.LayoutParams rp = new LinearLayout.LayoutParams(0, -2, 1);
        rp.leftMargin = pad;
        columns.addView(right, rp);
        root.addView(columns);

        ScrollView scroll = new ScrollView(c);
        scroll.setBackgroundColor(0xFF050C17);
        scroll.addView(root);
        return scroll;
    }

    @Override
    public void onDestroyView() {
        keep();
        super.onDestroyView();
    }

    private void load() {
        Instance selected = Instances.loadSelectedInstance();
        if (selected == null) return;
        instance = selected;
        name = empty(selected.name);
        version = selected.versionId;
        control = empty(selected.controlLayout);
        jvmArgs = empty(selected.jvmArgs);
        runtime = selected.selectedRuntime;
        renderer = selected.renderer;
        shared = selected.sharedData;
    }

    private static String empty(String s) { return s == null ? "" : s; }

    private void keep() {
        if (nameView == null) return;
        name = nameView.getText().toString();
        jvmArgs = argsView.getText().toString();
        shared = sharedView.isChecked();
        Runtime r = (Runtime) runtimeView.getSelectedItem();
        if (r != null) runtime = r.name.equals("<Default>") || r.versionString == null ? null : r.name;
        int i = rendererView.getSelectedItemPosition();
        if (i >= 0) renderer = i >= rendererIds.size() ? null : rendererIds.get(i);
    }

    private LinearLayout section(LinearLayout column, String title) {
        android.content.Context c = requireContext();
        LinearLayout box = Ui.box(c, LinearLayout.VERTICAL);
        box.setPadding(Ui.dp(c, 12), Ui.dp(c, 8), Ui.dp(c, 12), Ui.dp(c, 10));
        Ui.card(box, false);
        box.addView(Ui.text(c, title, Ui.CYAN, 12));
        column.addView(box, Ui.gap(c, -1, -2));
        return box;
    }

    private LinearLayout row(TextView value, View button) {
        LinearLayout row = Ui.box(requireContext(), LinearLayout.HORIZONTAL);
        row.setGravity(Gravity.CENTER_VERTICAL);
        row.addView(value, new LinearLayout.LayoutParams(0, -2, 1));
        row.addView(button);
        return row;
    }

    private EditText input(String value, String hint) {
        EditText e = new EditText(requireContext());
        e.setSingleLine(true);
        e.setText(value);
        e.setHint(hint);
        e.setTextColor(0xFFFFFFFF);
        e.setHintTextColor(0xFFA9B8D0);
        e.setTextSize(14);
        return e;
    }

    private void toast(String s) {
        if (getContext() != null) Toast.makeText(getContext(), s, Toast.LENGTH_LONG).show();
    }

    private void paintVersion() {
        versionView.setText(version != null ? version : "Installer will run after Save");
    }

    private void list(String title, List<String> items, java.util.function.IntConsumer done) {
        new AlertDialog.Builder(requireContext()).setTitle(title)
                .setItems(items.toArray(new String[0]), (d, i) -> done.accept(i)).show();
    }

    // ---- version: type -> game version -> loader version ----
    private void pickType() {
        list("Select type", Arrays.asList(TYPES), this::pickGameVersion);
    }

    private void pickGameVersion(int type) {
        JVersionList all = (JVersionList) ExtraCore.getValue(ExtraConstants.RELEASE_TABLE);
        if (all == null || all.versions == null) {
            toast("The version list is still loading, try again");
            return;
        }
        String wanted = type == 1 ? "snapshot" : type == 2 ? "old_beta" : type == 3 ? "old_alpha" : "release";
        List<String> ids = new ArrayList<>();
        for (JVersionList.Version v : all.versions) if (wanted.equals(v.type)) ids.add(v.id);
        list(TYPES[type] + " - game version", ids, i -> {
            if (type < 4) setVersion(ids.get(i), null, null);
            else pickLoader(type, ids.get(i));
        });
    }

    private void pickLoader(int type, String mc) {
        int id = type == 4 ? LoaderPickFragment.OPTIFINE : type == 5 ? LoaderPickFragment.FORGE
                : type == 6 ? LoaderPickFragment.NEOFORGE : type == 7 ? LoaderPickFragment.FABRIC : LoaderPickFragment.QUILT;
        toast("Loading " + TYPES[type] + " versions...");
        MojoApplication.sExecutorService.execute(() -> {
            try {
                List<LoaderPickFragment.Choice> found = LoaderPickFragment.load(id, mc);
                List<String> labels = new ArrayList<>();
                for (LoaderPickFragment.Choice choice : found) labels.add(choice.label);
                Tools.runOnUiThread(() -> {
                    if (getView() == null) return;
                    if (found.isEmpty()) toast("No " + TYPES[type] + " for " + mc);
                    else list(TYPES[type] + " for " + mc, labels, i -> prepare(type, mc, found.get(i).value));
                });
            } catch (Exception e) {
                Tools.showErrorRemote(e);
            }
        });
    }

    private void prepare(int type, String mc, Object loader) {
        toast("Preparing " + TYPES[type] + "...");
        MojoApplication.sExecutorService.execute(() -> {
            try {
                String id = null, icon = null;
                InstanceInstaller run = null;
                if (type >= 7) {
                    FabriclikeUtils utils = type == 7 ? FabriclikeUtils.FABRIC_UTILS : FabriclikeUtils.QUILT_UTILS;
                    id = utils.install(mc, (String) loader);
                    if (id == null) throw new IOException("Cannot read loader metadata");
                    icon = utils.getIconName();
                } else if (type >= 5) {
                    ForgelikeUtils utils = type == 5 ? ForgelikeUtils.FORGE_UTILS : ForgelikeUtils.NEOFORGE_UTILS;
                    run = utils.createInstaller((String) loader);
                    icon = utils.getIconName();
                } else {
                    OptiFineUtils.OptiFineVersion v = (OptiFineUtils.OptiFineVersion) loader;
                    new OptiFineDownloadTask(v).prepareForInstall();
                    run = OptiFineUtils.createInstaller(v);
                }
                String newId = id, newIcon = icon;
                InstanceInstaller newInstaller = run;
                Tools.runOnUiThread(() -> setVersion(newId, newInstaller, newIcon));
            } catch (Exception e) {
                Tools.showErrorRemote(e);
            }
        });
    }

    private void setVersion(String id, InstanceInstaller run, String icon) {
        version = id;
        installer = run;
        loaderIcon = icon;
        versionChanged = true;
        if (getView() != null) {
            paintVersion();
            toast("Version chosen. Press Save.");
        }
    }

    // ---- renderers ----
    private void fillRenderers() {
        RendererCache.releaseRendererCache();
        RendererCache cache = RendererCache.getCompatibleRenderers(requireContext());
        rendererIds = new ArrayList<>(cache.rendererIds);
        List<String> names = new ArrayList<>(Arrays.asList(cache.rendererDisplayNames));
        names.add(getString(R.string.global_default));
        rendererView.setAdapter(new ArrayAdapter<>(requireContext(), R.layout.item_simple_list_1, names));
        int i = renderer == null ? -1 : rendererIds.indexOf(renderer);
        rendererView.setSelection(i < 0 ? rendererIds.size() : i);
    }

    private void warnImport() {
        new AlertDialog.Builder(requireContext()).setTitle("Import renderer")
                .setMessage("Pick a .so, .zip or .apk made for this device. A renderer is program code that can access "
                        + "everything in the launcher, including your accounts. Import only files you trust.")
                .setNegativeButton(android.R.string.cancel, null)
                .setPositiveButton("Choose file", (d, w) -> picker.launch("*/*")).show();
    }

    private void importRenderer(Uri uri) {
        if (uri == null) return;
        android.content.Context context = requireContext().getApplicationContext();
        toast("Importing...");
        MojoApplication.sExecutorService.execute(() -> {
            File dir = new File(CustomRenderSpec.home(), UUID.randomUUID().toString());
            try {
                String file = Tools.getFileName(context, uri);
                if (file == null) throw new IOException("Unknown file name");
                file = new File(file).getName();
                if (!dir.mkdirs()) throw new IOException("Cannot create renderer folder");
                List<String> libs = unpack(context, uri, file, dir);
                if (libs.isEmpty()) throw new IOException("No .so library for " + Build.SUPPORTED_ABIS[0] + " in this file");
                Collections.sort(libs);
                String title = file.replaceAll("\\.(so|zip|apk)$", "");
                Tools.runOnUiThread(() -> {
                    if (getView() == null) {
                        delete(dir);
                        return;
                    }
                    if (libs.size() == 1) pickGles(dir, title, libs.get(0));
                    else list("Which is the main renderer library?", libs, i -> pickGles(dir, title, libs.get(i)));
                });
            } catch (Exception e) {
                delete(dir);
                Tools.showErrorRemote(e);
            }
        });
    }

    private static List<String> unpack(android.content.Context context, Uri uri, String file, File dir) throws IOException {
        File temp = File.createTempFile("renderer", ".tmp", context.getCacheDir());
        List<String> libs = new ArrayList<>();
        try {
            try (InputStream in = context.getContentResolver().openInputStream(uri)) {
                if (in == null) throw new IOException("Cannot open file");
                copy(in, temp);
            }
            if (file.endsWith(".so")) {
                File out = new File(dir, file);
                try (InputStream in = new FileInputStream(temp)) { copy(in, out); }
                if (!fits(out)) throw new IOException(file + " is not made for this device");
                libs.add(file);
                return libs;
            }
            try (ZipFile zip = new ZipFile(temp)) {
                for (ZipEntry e : Collections.list(zip.entries())) {
                    String path = e.getName();
                    if (e.isDirectory() || !path.endsWith(".so")) continue;
                    String base = new File(path).getName();
                    File out = new File(dir, base);
                    File part = new File(dir, base + ".part");
                    try (InputStream in = zip.getInputStream(e)) { copy(in, part); }
                    // keeps only the build that matches this device
                    if (fits(part) && !out.exists() && part.renameTo(out)) libs.add(base);
                    else part.delete();
                }
            }
            return libs;
        } finally {
            temp.delete();
        }
    }

    private static boolean fits(File lib) throws IOException {
        String abi = Build.SUPPORTED_ABIS[0];
        // process bitness decides which ABI can be loaded
        if (!android.os.Process.is64Bit()) abi = Build.SUPPORTED_32_BIT_ABIS[0];
        int machine = abi.startsWith("arm64") ? 183 : abi.startsWith("arm") ? 40 : abi.equals("x86_64") ? 62 : 3;
        byte[] h = new byte[20];
        try (DataInputStream in = new DataInputStream(new FileInputStream(lib))) {
            in.readFully(h);
        } catch (EOFException e) {
            return false;
        }
        return h[0] == 0x7F && h[1] == 'E' && h[2] == 'L' && h[3] == 'F' && ((h[18] & 0xFF) | (h[19] & 0xFF) << 8) == machine;
    }

    private static void copy(InputStream in, File out) throws IOException {
        try (OutputStream o = new FileOutputStream(out)) {
            byte[] buffer = new byte[16384];
            for (int n; (n = in.read(buffer)) != -1; ) o.write(buffer, 0, n);
        }
    }

    private static void delete(File dir) {
        File[] files = dir.listFiles();
        if (files != null) for (File f : files) f.delete();
        dir.delete();
    }

    private void pickGles(File dir, String title, String library) {
        new AlertDialog.Builder(requireContext()).setTitle("Renderer type")
                .setItems(new String[]{"OpenGL ES 2 (GL4ES type)", "OpenGL ES 3"}, (d, which) -> {
                    try {
                        JSONObject info = new JSONObject().put("name", title).put("library", library).put("gles", which + 2);
                        Tools.write(new File(dir, "info.json"), info.toString());
                        keep();
                        renderer = CustomRenderSpec.PREFIX + dir.getName();
                        fillRenderers();
                        toast("Imported. Press Save to use it for this version.");
                    } catch (Exception e) {
                        delete(dir);
                        Tools.showError(requireContext(), e);
                    }
                })
                .setOnCancelListener(d -> delete(dir)).show();
    }

    private void removeRenderer() {
        List<CustomRenderSpec> all = CustomRenderSpec.all();
        if (all.isEmpty()) {
            toast("No imported renderer");
            return;
        }
        List<String> names = new ArrayList<>();
        for (CustomRenderSpec s : all) names.add(s.name());
        list("Remove which renderer?", names, i -> {
            keep();
            if (all.get(i).tag().equals(renderer)) renderer = null;
            delete(all.get(i).directory());
            fillRenderers();
        });
    }

    private void save() {
        if (!com.kdt.mcgui.ProgressLayout.ensureNoOngoingTasks(requireContext())) return;
        keep();
        try {
            if (versionChanged) {
                instance.versionId = version;
                instance.installer = installer;
                if (loaderIcon != null) instance.icon = loaderIcon;
            }
            instance.controlLayout = control.isEmpty() ? null : control;
            instance.jvmArgs = jvmArgs.isEmpty() ? null : jvmArgs;
            instance.selectedRuntime = runtime;
            instance.renderer = renderer;
            instance.sharedData = shared;
            InstanceIconProvider.dropIcon(instance);
            if (!name.isEmpty() && !name.equals(instance.name)) Instances.renameInstanceDirectory(instance, name);
            instance.name = name;
            instance.write();
            if (versionChanged && installer != null) installer.start();
            Tools.backToMainMenu(requireActivity());
        } catch (Exception e) {
            Tools.showError(requireContext(), e);
        }
    }

    @Override
    public float getAspectRatio() { return 1f; }

    @Override
    public int getTargetMaxSide() { return iconSize; }

    @Override
    public void onCropped(Bitmap bitmap) {
        if (iconView != null) iconView.setImageBitmap(bitmap);
        try {
            if (instance != null) instance.encodeNewIcon(bitmap);
        } catch (IOException e) {
            Tools.showErrorRemote(e);
        }
    }

    @Override
    public void onFailed(Exception e) { Tools.showErrorRemote(e); }
}
''')

v = 'fragments/VersionsFragment.java'
patch(v, '{"Open this directory", ', '{"Edit", "Open this directory", ')
patch(v, '''                case 0: browse(instance.getGameDirectory()); break;
                case 1: browse(new File(Tools.DIR_GAME_HOME)); break;
                case 2: rename(instance, name); break;
                case 3: copy(instance, name); break;''', '''                case 0:
                    Instances.setSelectedInstance(item);
                    Tools.swapFragment(requireActivity(), EditVersionFragment.class, EditVersionFragment.TAG, null);
                    break;
                case 1: browse(instance.getGameDirectory()); break;
                case 2: browse(new File(Tools.DIR_GAME_HOME)); break;
                case 3: rename(instance, name); break;
                case 4: copy(instance, name); break;''')
m.write_text(sub(m.read_text(), 'mEditProfileButton.setOnClickListener(v -> mVersionSpinner.openProfileEditor(requireActivity()));',
    'mEditProfileButton.setOnClickListener(v ->\n                Tools.swapFragment(requireActivity(), EditVersionFragment.class, EditVersionFragment.TAG, null));'))
print('renderer import + edit page added')

# ---- Downloads: one page with images, installed list and version picking ----
cb = 'fragments/ContentBrowserFragment.java'
patch(cb, 'private static void copy(InputStream in, File out)', 'static void copy(InputStream in, File out)')
patch(cb, 'private static void unzipWorld(File zip, File world)', 'static void unzipWorld(File zip, File world)')

jwrite('DownloadsFragment', r'''import android.app.AlertDialog;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.net.Uri;
import android.os.Bundle;
import android.util.LruCache;
import android.view.Gravity;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.*;
import androidx.activity.result.ActivityResultLauncher;
import androidx.activity.result.contract.ActivityResultContracts;
import androidx.fragment.app.Fragment;
import com.kdt.mcgui.ProgressLayout;
import org.json.JSONArray;
import org.json.JSONObject;
import java.io.*;
import java.net.HttpURLConnection;
import java.net.URL;
import java.net.URLEncoder;
import java.security.MessageDigest;
import java.util.*;
import java.util.regex.Matcher;
import java.util.regex.Pattern;
import java.util.zip.ZipEntry;
import java.util.zip.ZipFile;
import git.artdeell.mojo.JVersionList;
import git.artdeell.mojo.MojoApplication;
import git.artdeell.mojo.R;
import git.artdeell.mojo.Tools;
import git.artdeell.mojo.extra.ExtraConstants;
import git.artdeell.mojo.extra.ExtraCore;
import git.artdeell.mojo.instances.Instance;
import git.artdeell.mojo.instances.Instances;
import git.artdeell.mojo.modding.modpacks.api.ModrinthApi;
import git.artdeell.mojo.modding.modpacks.models.Constants;
import git.artdeell.mojo.modding.modpacks.models.ModDetail;
import git.artdeell.mojo.modding.modpacks.models.ModItem;

public class DownloadsFragment extends Fragment {
    public static final String TAG = "DownloadsFragment";
    private static final String API = "https://api.modrinth.com/v2/";
    private static final int MOD = 0, PACK = 1, SHADER = 2, RESOURCE = 3, WORLD = 4;
    private static final String[] TITLES = {"Mods", "Modpacks", "Shader Packs", "Resource Packs", "Worlds"};
    private static final String[] TYPES = {"mod", "modpack", "shader", "resourcepack", "world"};
    private static final String[] FOLDERS = {"mods", "", "shaderpacks", "resourcepacks", "saves"};
    private static final String[] LOADERS = {"fabric", "forge", "neoforge", "quilt"};
    private static final LruCache<String, Bitmap> IMAGES = new LruCache<>(120);

    private static class Item {
        String id, title, info, image, button = "Download";
        File file;
        Runnable action;
    }

    private final List<Item> items = new ArrayList<>();
    private final TextView[] tabs = new TextView[5];
    private final Set<String> busy = new HashSet<>();
    private BaseAdapter adapter;
    private TextView browseTab, installedTab, targetButton, versionButton, loaderButton, addButton, status;
    private LinearLayout searchRow;
    private EditText search;
    private Instance target;
    private String mcVersion = "", loader = "fabric";
    private int category = MOD, generation;
    private boolean installed;

    private final ActivityResultLauncher<String> picker = registerForActivityResult(
            new ActivityResultContracts.GetContent(), this::addFile);

    public DownloadsFragment() { super(); }

    @Override
    public View onCreateView(LayoutInflater inflater, ViewGroup parent, Bundle state) {
        android.content.Context c = requireContext();
        int pad = Ui.dp(c, 8);
        if (target == null) setTarget(Instances.loadSelectedInstance());

        LinearLayout root = Ui.box(c, LinearLayout.HORIZONTAL);
        root.setBackgroundColor(0xFF050C17);
        root.setPadding(pad, pad, pad, pad);

        LinearLayout side = Ui.box(c, LinearLayout.VERTICAL);
        side.setPadding(pad, pad, pad, pad);
        Ui.card(side, false);
        side.addView(Ui.text(c, "DOWNLOADS", Ui.CYAN, 12));
        for (int i = 0; i < TITLES.length; i++) {
            int index = i;
            tabs[i] = Ui.button(c, TITLES[i], false, v -> {
                category = index;
                refresh();
            });
            side.addView(tabs[i], new LinearLayout.LayoutParams(-1, 0, 1));
            ((LinearLayout.LayoutParams) tabs[i].getLayoutParams()).topMargin = Ui.dp(c, 6);
        }
        side.addView(Ui.button(c, "Return", false, v -> Tools.removeCurrentFragment(requireActivity())), Ui.gap(c, -1, -2));
        root.addView(side, new LinearLayout.LayoutParams(0, -1, 22));

        LinearLayout main = Ui.box(c, LinearLayout.VERTICAL);
        LinearLayout top = Ui.box(c, LinearLayout.HORIZONTAL);
        browseTab = Ui.button(c, "Browse", false, v -> { installed = false; refresh(); });
        installedTab = Ui.button(c, "Installed", false, v -> { installed = true; refresh(); });
        targetButton = Ui.button(c, "", false, v -> pickTarget());
        targetButton.setSingleLine(true);
        top.addView(browseTab, new LinearLayout.LayoutParams(0, -2, 1));
        top.addView(installedTab, new LinearLayout.LayoutParams(0, -2, 1));
        top.addView(targetButton, new LinearLayout.LayoutParams(0, -2, 2));
        main.addView(top);

        searchRow = Ui.box(c, LinearLayout.HORIZONTAL);
        search = new EditText(c);
        search.setHint("Search");
        search.setSingleLine(true);
        search.setTextColor(0xFFFFFFFF);
        search.setHintTextColor(0xFFA9B8D0);
        searchRow.addView(search, new LinearLayout.LayoutParams(0, -2, 1));
        versionButton = Ui.button(c, "", false, v -> pickMcVersion());
        loaderButton = Ui.button(c, "", false, v -> choose("Mod loader", Arrays.asList(LOADERS), i -> {
            loader = LOADERS[i];
            refresh();
        }));
        searchRow.addView(versionButton);
        searchRow.addView(loaderButton);
        searchRow.addView(Ui.button(c, "Search", true, v -> refresh()));
        main.addView(searchRow, Ui.gap(c, -1, -2));

        addButton = Ui.button(c, "+ Add from file", false, v -> {
            if (category != PACK && target == null) toast("Select a version first");
            else picker.launch("*/*");
        });
        main.addView(addButton, Ui.gap(c, -1, -2));
        status = Ui.text(c, "", Ui.CYAN, 13);
        main.addView(status);

        ListView list = new ListView(c);
        list.setDivider(null);
        list.setDividerHeight(pad);
        adapter = new BaseAdapter() {
            public int getCount() { return items.size(); }
            public Object getItem(int i) { return items.get(i); }
            public long getItemId(int i) { return i; }
            public View getView(int i, View old, ViewGroup p) { return row(items.get(i)); }
        };
        list.setAdapter(adapter);
        main.addView(list, new LinearLayout.LayoutParams(-1, 0, 1));
        LinearLayout.LayoutParams mp = new LinearLayout.LayoutParams(0, -1, 78);
        mp.leftMargin = pad;
        root.addView(main, mp);
        refresh();
        return root;
    }

    // ---- state ----
    private void setTarget(Instance instance) {
        target = instance;
        mcVersion = "";
        if (instance == null || instance.versionId == null) return;
        String id = instance.versionId.toLowerCase(Locale.ROOT);
        Matcher m = Pattern.compile("(?<![\\d.])(1\\.\\d+(\\.\\d+)?|2[6-9]\\.\\d+(\\.\\d+)?)(?![\\d.])").matcher(id);
        // loader ids can end with the game version, so the last match is the game version for fabric
        while (m.find()) mcVersion = m.group(1);
        for (String l : new String[]{"neoforge", "fabric", "quilt", "forge"})
            if (id.contains(l)) { loader = l; break; }
    }

    private void refresh() {
        int current = ++generation;
        for (int i = 0; i < tabs.length; i++) Ui.card(tabs[i], i == category);
        Ui.card(browseTab, !installed);
        Ui.card(installedTab, installed);
        targetButton.setText("Install to: " + (target == null ? "choose" : label(target)));
        targetButton.setVisibility(category == PACK ? View.INVISIBLE : View.VISIBLE);
        versionButton.setText("MC: " + (mcVersion.isEmpty() ? "Any" : mcVersion));
        loaderButton.setText(loader);
        loaderButton.setVisibility(category == MOD ? View.VISIBLE : View.GONE);
        searchRow.setVisibility(installed || category == WORLD ? View.GONE : View.VISIBLE);
        addButton.setVisibility(installed || category == WORLD ? View.VISIBLE : View.GONE);
        addButton.setText(category == PACK ? "+ Import modpack file" : "+ Add from file");
        items.clear();
        adapter.notifyDataSetChanged();
        status.setText("");
        if (installed) loadInstalled(current);
        else if (category == WORLD) status.setText("Worlds cannot be browsed here. Add a world .zip from your phone.");
        else searchOnline(current, 0);
    }

    private static String label(Instance i) {
        return i.name == null || i.name.isEmpty() ? String.valueOf(i.versionId) : i.name;
    }

    private File folder() {
        return target == null ? null : new File(target.getGameDirectory(), FOLDERS[category]);
    }

    private void show(int current, List<Item> found, String message) {
        ui(() -> {
            if (current != generation) return;
            items.addAll(found);
            adapter.notifyDataSetChanged();
            status.setText(message);
        });
    }

    private void ui(java.lang.Runnable r) {
        Tools.runOnUiThread(() -> {
            if (getView() != null) r.run();
        });
    }

    private void toast(String s) {
        if (getContext() != null) Toast.makeText(getContext(), s, Toast.LENGTH_LONG).show();
    }

    private void choose(String title, List<String> options, java.util.function.IntConsumer done) {
        new AlertDialog.Builder(requireContext()).setTitle(title)
                .setItems(options.toArray(new String[0]), (d, i) -> done.accept(i)).show();
    }

    private void pickTarget() {
        try {
            List<Instance> all = Instances.loadAllInstances();
            List<String> names = new ArrayList<>();
            for (Instance i : all) names.add(label(i) + "  (" + i.versionId + ")");
            choose("Select version", names, i -> {
                setTarget(all.get(i));
                refresh();
            });
        } catch (IOException e) {
            Tools.showError(requireContext(), e);
        }
    }

    private void pickMcVersion() {
        JVersionList all = (JVersionList) ExtraCore.getValue(ExtraConstants.RELEASE_TABLE);
        if (all == null || all.versions == null) {
            toast("The version list is still loading");
            return;
        }
        List<String> ids = new ArrayList<>();
        ids.add("Any");
        for (JVersionList.Version v : all.versions) if ("release".equals(v.type)) ids.add(v.id);
        choose("Game version", ids, i -> {
            mcVersion = i == 0 ? "" : ids.get(i);
            refresh();
        });
    }

    // ---- network ----
    private static HttpURLConnection open(String url) throws IOException {
        HttpURLConnection c = (HttpURLConnection) new URL(url).openConnection();
        c.setRequestProperty("User-Agent", "Niloy109/MojoLauncher");
        c.setConnectTimeout(15000);
        c.setReadTimeout(30000);
        return c;
    }

    private static String body(HttpURLConnection c) throws IOException {
        if (c.getResponseCode() != 200) throw new IOException("HTTP " + c.getResponseCode());
        try (InputStream in = c.getInputStream();
             Scanner s = new Scanner(in, "UTF-8").useDelimiter("\\A")) {
            return s.hasNext() ? s.next() : "";
        }
    }

    private static String enc(String s) throws IOException { return URLEncoder.encode(s, "UTF-8"); }

    private void searchOnline(int current, int offset) {
        int type = category;
        String query = search.getText().toString(), mc = mcVersion, mod = loader;
        status.setText("Loading...");
        MojoApplication.sExecutorService.execute(() -> {
            try {
                JSONArray facets = new JSONArray().put(new JSONArray().put("project_type:" + TYPES[type]));
                if (!mc.isEmpty()) facets.put(new JSONArray().put("versions:" + mc));
                if (type == MOD) facets.put(new JSONArray().put("categories:" + mod));
                JSONArray hits = new JSONObject(body(open(API + "search?limit=30&offset=" + offset + "&query=" + enc(query)
                        + "&facets=" + enc(facets.toString())))).getJSONArray("hits");
                List<Item> found = new ArrayList<>();
                for (int i = 0; i < hits.length(); i++) {
                    JSONObject h = hits.getJSONObject(i);
                    Item item = new Item();
                    item.id = h.getString("project_id");
                    item.title = h.optString("title");
                    item.info = h.optString("description") + "\n" + h.optString("author") + "  \u2022  "
                            + h.optInt("downloads") + " downloads";
                    item.image = h.optString("icon_url");
                    item.action = () -> pickFileVersion(item);
                    found.add(item);
                }
                if (found.size() == 30) {
                    Item more = new Item();
                    more.title = "More results";
                    more.info = "";
                    more.button = "Load more";
                    more.action = () -> {
                        items.remove(more);
                        searchOnline(current, offset + 30);
                    };
                    found.add(more);
                }
                show(current, found, found.isEmpty() && offset == 0 ? "Nothing found" : "");
            } catch (Exception e) {
                show(current, new ArrayList<>(), "Search failed: " + e.getMessage());
            }
        });
    }

    private void pickFileVersion(Item item) {
        if (category == PACK) {
            pickModpackVersion(item);
            return;
        }
        if (target == null) {
            toast("Select a version first");
            return;
        }
        int type = category;
        File dir = folder();
        String mc = mcVersion, mod = loader;
        status.setText("Loading versions of " + item.title + "...");
        MojoApplication.sExecutorService.execute(() -> {
            try {
                String url = API + "project/" + item.id + "/version?include_changelog=false";
                if (!mc.isEmpty()) url += "&game_versions=" + enc("[\"" + mc + "\"]");
                if (type == MOD) url += "&loaders=" + enc("[\"" + mod + "\"]");
                JSONArray versions = new JSONArray(body(open(url)));
                List<String> names = new ArrayList<>();
                for (int i = 0; i < versions.length(); i++) {
                    JSONObject v = versions.getJSONObject(i);
                    names.add(v.optString("version_number") + "  (" + v.getJSONArray("game_versions").join(", ").replace("\"", "") + ")");
                }
                ui(() -> {
                    status.setText(names.isEmpty() ? "No file for MC " + mc : "");
                    if (!names.isEmpty()) choose(item.title, names, i -> download(item, versions.optJSONObject(i), dir));
                });
            } catch (Exception e) {
                ui(() -> status.setText("Failed: " + e.getMessage()));
            }
        });
    }

    private void download(Item item, JSONObject version, File dir) {
        if (!busy.add(item.id)) {
            toast("Already downloading");
            return;
        }
        status.setText("Downloading " + item.title + "...");
        MojoApplication.sExecutorService.execute(() -> {
            String message;
            try {
                JSONArray files = version.getJSONArray("files");
                JSONObject file = files.getJSONObject(0);
                for (int i = 0; i < files.length(); i++)
                    if (files.getJSONObject(i).optBoolean("primary")) file = files.getJSONObject(i);
                if (!dir.isDirectory() && !dir.mkdirs()) throw new IOException("cannot create folder");
                File out = new File(dir, new File(file.getString("filename")).getName());
                File part = new File(dir, out.getName() + ".part");
                HttpURLConnection c = open(file.getString("url"));
                if (c.getResponseCode() != 200) throw new IOException("HTTP " + c.getResponseCode());
                try (InputStream in = c.getInputStream()) {
                    ContentBrowserFragment.copy(in, part);
                }
                if (!part.renameTo(out)) throw new IOException("cannot save file");
                remember(dir, out.getName(), item.title, item.image);
                message = "Installed: " + out.getName();
            } catch (Exception e) {
                message = "Install failed: " + e.getMessage();
            }
            String result = message;
            ui(() -> {
                busy.remove(item.id);
                status.setText(result);
            });
        });
    }

    private void pickModpackVersion(Item item) {
        status.setText("Loading versions of " + item.title + "...");
        MojoApplication.sExecutorService.execute(() -> {
            try {
                ModDetail detail = new ModrinthApi().getModDetails(new ModItem(Constants.SOURCE_MODRINTH, true,
                        item.id, item.title, "", item.image));
                if (detail == null) throw new IOException("could not load versions");
                ui(() -> {
                    status.setText("");
                    choose(item.title, Arrays.asList(detail.versionNames), i -> {
                        if (!ProgressLayout.ensureNoOngoingTasks(requireContext())) return;
                        File dir = new File(Tools.DIR_GAME_HOME);
                        String image = item.image, title = item.title;
                        MojoApplication.sExecutorService.execute(() -> remember(dir, title, title, image));
                        new ModrinthApi().handleModpackInstallation(requireContext().getApplicationContext(), detail, i);
                        status.setText("Installing " + title + ", watch the progress bar");
                    });
                });
            } catch (Exception e) {
                ui(() -> status.setText("Failed: " + e.getMessage()));
            }
        });
    }

    // ---- record of downloaded things: name, title, picture ----
    private static File record(File dir) { return new File(dir, ".skynet_downloads.json"); }

    private static synchronized JSONObject records(File dir) {
        try {
            return new JSONObject(Tools.read(record(dir).getAbsolutePath()));
        } catch (Exception e) {
            return new JSONObject();
        }
    }

    private static synchronized void remember(File dir, String key, String title, String image) {
        try {
            JSONObject all = records(dir);
            all.put(key, new JSONObject().put("title", title).put("image", image));
            Tools.write(record(dir), all.toString());
        } catch (Exception e) {
            android.util.Log.w(TAG, "Cannot save download record", e);
        }
    }

    // ---- installed list ----
    private void loadInstalled(int current) {
        int type = category;
        if (type == PACK) {
            loadPacks(current);
            return;
        }
        File dir = folder();
        if (dir == null) {
            status.setText("Select a version first");
            return;
        }
        status.setText("Loading...");
        MojoApplication.sExecutorService.execute(() -> {
            File[] files = dir.listFiles(f -> {
                String n = f.getName().toLowerCase(Locale.ROOT);
                if (type == WORLD) return f.isDirectory();
                if (type == MOD) return n.endsWith(".jar") || n.endsWith(".jar.disabled");
                return n.endsWith(".zip") || (type == RESOURCE && f.isDirectory());
            });
            if (files == null) files = new File[0];
            Arrays.sort(files);
            if (type != WORLD) identify(dir, files);
            JSONObject known = records(dir);
            List<Item> found = new ArrayList<>();
            for (File f : files) {
                JSONObject r = known.optJSONObject(f.getName());
                Item item = new Item();
                item.file = f;
                item.title = r == null ? f.getName() : r.optString("title");
                item.info = f.getName();
                item.image = r == null ? "" : r.optString("image");
                if (item.image.isEmpty() || item.image.equals("null")) item.image = "file:" + f.getAbsolutePath();
                item.button = "Delete";
                item.action = () -> delete(item);
                found.add(item);
            }
            show(current, found, found.isEmpty() ? "Nothing installed yet" : found.size() + " installed");
        });
    }

    /** Looks up files that have no record yet by their hash, to get names and pictures. */
    private static void identify(File dir, File[] files) {
        try {
            JSONObject known = records(dir);
            Map<String, String> unknown = new HashMap<>();
            for (File f : files)
                if (f.isFile() && !known.has(f.getName()) && unknown.size() < 100) unknown.put(sha1(f), f.getName());
            if (unknown.isEmpty()) return;
            HttpURLConnection c = open(API + "version_files");
            c.setDoOutput(true);
            c.setRequestProperty("Content-Type", "application/json");
            try (OutputStream o = c.getOutputStream()) {
                o.write(new JSONObject().put("algorithm", "sha1").put("hashes", new JSONArray(unknown.keySet()))
                        .toString().getBytes("UTF-8"));
            }
            JSONObject matches = new JSONObject(body(c));
            Map<String, List<String>> byProject = new HashMap<>();
            for (Iterator<String> it = matches.keys(); it.hasNext(); ) {
                String hash = it.next();
                String id = matches.getJSONObject(hash).getString("project_id");
                byProject.computeIfAbsent(id, k -> new ArrayList<>()).add(unknown.get(hash));
            }
            if (byProject.isEmpty()) return;
            JSONArray projects = new JSONArray(body(open(API + "projects?ids="
                    + enc(new JSONArray(byProject.keySet()).toString()))));
            for (int i = 0; i < projects.length(); i++) {
                JSONObject p = projects.getJSONObject(i);
                List<String> names = byProject.get(p.getString("id"));
                if (names == null) continue;
                for (String name : names) remember(dir, name, p.optString("title"), p.optString("icon_url"));
            }
        } catch (Exception e) {
            android.util.Log.w(TAG, "Cannot identify files", e);
        }
    }

    private static String sha1(File file) throws Exception {
        MessageDigest digest = MessageDigest.getInstance("SHA-1");
        try (InputStream in = new FileInputStream(file)) {
            byte[] buffer = new byte[16384];
            for (int n; (n = in.read(buffer)) != -1; ) digest.update(buffer, 0, n);
        }
        StringBuilder hex = new StringBuilder();
        for (byte b : digest.digest()) hex.append(String.format("%02x", b & 0xFF));
        return hex.toString();
    }

    private void loadPacks(int current) {
        MojoApplication.sExecutorService.execute(() -> {
            try {
                JSONObject known = records(new File(Tools.DIR_GAME_HOME));
                List<Item> found = new ArrayList<>();
                for (Instance i : Instances.loadAllInstances()) {
                    JSONObject r = known.optJSONObject(String.valueOf(i.name));
                    File icon = new File(i.getRoot(), "icon.webp");
                    if (r == null && !icon.isFile()) continue;
                    Item item = new Item();
                    item.title = label(i);
                    item.info = i.versionId == null ? "Waiting for installer" : i.versionId;
                    item.image = icon.isFile() ? "file:" + icon.getAbsolutePath() : r.optString("image");
                    item.button = "Select";
                    item.action = () -> {
                        Instances.setSelectedInstance(i);
                        setTarget(i);
                        toast(item.title + " selected");
                    };
                    found.add(item);
                }
                show(current, found, found.isEmpty() ? "No modpack installed yet" : found.size() + " installed");
            } catch (IOException e) {
                show(current, new ArrayList<>(), "Failed: " + e.getMessage());
            }
        });
    }

    private void delete(Item item) {
        new AlertDialog.Builder(requireContext()).setTitle("Delete " + item.title + "?")
                .setMessage(category == WORLD ? "This world will be lost forever." : "The file will be removed.")
                .setNegativeButton(android.R.string.cancel, null)
                .setPositiveButton("Delete", (d, w) -> {
                    try {
                        if (item.file.isDirectory()) org.apache.commons.io.FileUtils.deleteDirectory(item.file);
                        else if (!item.file.delete()) throw new IOException("Cannot delete file");
                    } catch (IOException e) {
                        Tools.showError(requireContext(), e);
                    }
                    refresh();
                }).show();
    }

    // ---- add own files ----
    private void addFile(Uri uri) {
        if (uri == null) return;
        android.content.Context context = requireContext().getApplicationContext();
        int type = category;
        File dir = type == PACK ? null : folder();
        if (type != PACK && dir == null) return;
        status.setText("Adding...");
        MojoApplication.sExecutorService.execute(() -> {
            String message;
            File temp = null;
            try {
                String name = Tools.getFileName(context, uri);
                if (name == null) throw new IOException("unknown file name");
                name = new File(name).getName();
                String lower = name.toLowerCase(Locale.ROOT);
                String ext = type == MOD ? ".jar" : type == PACK ? ".mrpack" : ".zip";
                if (!lower.endsWith(ext)) throw new IOException(name + " is not a " + ext + " file");
                temp = File.createTempFile("add", ".tmp", context.getCacheDir());
                try (InputStream in = context.getContentResolver().openInputStream(uri)) {
                    if (in == null) throw new IOException("cannot open " + name);
                    ContentBrowserFragment.copy(in, temp);
                }
                String base = name.substring(0, name.length() - ext.length());
                if (type == PACK) {
                    new ModrinthApi().installLocalModpack(base, temp, "");
                } else {
                    if (!dir.isDirectory() && !dir.mkdirs()) throw new IOException("cannot create folder");
                    if (type == WORLD) {
                        ContentBrowserFragment.unzipWorld(temp, new File(dir, base));
                    } else {
                        File out = new File(dir, name);
                        if (out.exists()) throw new IOException(name + " already exists");
                        try (InputStream in = new FileInputStream(temp)) { ContentBrowserFragment.copy(in, out); }
                    }
                }
                message = "Added " + name;
            } catch (Exception e) {
                message = "Failed: " + e.getMessage();
            } finally {
                if (temp != null) temp.delete();
            }
            String result = message;
            ui(() -> {
                refresh();
                status.setText(result);
            });
        });
    }

    // ---- rows and pictures ----
    private View row(Item item) {
        android.content.Context c = requireContext();
        LinearLayout row = Ui.box(c, LinearLayout.HORIZONTAL);
        row.setGravity(Gravity.CENTER_VERTICAL);
        row.setPadding(Ui.dp(c, 10), Ui.dp(c, 10), Ui.dp(c, 10), Ui.dp(c, 10));
        Ui.card(row, false);
        ImageView image = new ImageView(c);
        image.setScaleType(ImageView.ScaleType.CENTER_CROP);
        picture(image, item.image);
        row.addView(image, new LinearLayout.LayoutParams(Ui.dp(c, 52), Ui.dp(c, 52)));
        LinearLayout text = Ui.box(c, LinearLayout.VERTICAL);
        text.setPadding(Ui.dp(c, 10), 0, Ui.dp(c, 10), 0);
        text.addView(Ui.text(c, item.title, Ui.WHITE, 15));
        TextView info = Ui.text(c, item.info, Ui.GREY, 11);
        info.setMaxLines(3);
        text.addView(info);
        row.addView(text, new LinearLayout.LayoutParams(0, -2, 1));
        boolean danger = "Delete".equals(item.button);
        TextView button = Ui.button(c, item.button, !danger, v -> item.action.run());
        if (danger) button.setTextColor(0xFFFF7A85);
        row.addView(button);
        return row;
    }

    private void picture(ImageView view, String source) {
        view.setImageResource(R.drawable.ic_px_file);
        if (source == null || source.isEmpty() || source.equals("null")) return;
        view.setTag(source);
        Bitmap cached = IMAGES.get(source);
        if (cached != null) {
            view.setImageBitmap(cached);
            return;
        }
        MojoApplication.sExecutorService.execute(() -> {
            try {
                byte[] data = source.startsWith("file:") ? local(new File(source.substring(5))) : remote(source);
                if (data == null) return;
                BitmapFactory.Options options = new BitmapFactory.Options();
                options.inJustDecodeBounds = true;
                BitmapFactory.decodeByteArray(data, 0, data.length, options);
                options.inSampleSize = Math.max(1, Math.max(options.outWidth, options.outHeight) / 128);
                options.inJustDecodeBounds = false;
                Bitmap bitmap = BitmapFactory.decodeByteArray(data, 0, data.length, options);
                if (bitmap == null) return;
                IMAGES.put(source, bitmap);
                Tools.runOnUiThread(() -> {
                    if (source.equals(view.getTag())) view.setImageBitmap(bitmap);
                });
            } catch (Exception e) {
                android.util.Log.w(TAG, "No picture for " + source, e);
            }
        });
    }

    private static byte[] remote(String url) throws IOException {
        HttpURLConnection c = open(url);
        if (c.getResponseCode() != 200) return null;
        try (InputStream in = c.getInputStream()) { return bytes(in); }
    }

    /** Picture inside a local file: an image itself, a world folder or a resource pack. */
    private static byte[] local(File file) throws IOException {
        if (file.getName().endsWith(".webp")) {
            try (InputStream in = new FileInputStream(file)) { return bytes(in); }
        }
        if (file.isDirectory()) {
            File icon = new File(file, "icon.png");
            if (!icon.isFile()) icon = new File(file, "pack.png");
            if (!icon.isFile()) return null;
            try (InputStream in = new FileInputStream(icon)) { return bytes(in); }
        }
        try (ZipFile zip = new ZipFile(file)) {
            ZipEntry entry = zip.getEntry("pack.png");
            if (entry == null) entry = zip.getEntry("icon.png");
            if (entry == null || entry.getSize() > 4_000_000) return null;
            try (InputStream in = zip.getInputStream(entry)) { return bytes(in); }
        }
    }

    private static byte[] bytes(InputStream in) throws IOException {
        ByteArrayOutputStream out = new ByteArrayOutputStream();
        byte[] buffer = new byte[8192];
        for (int n; (n = in.read(buffer)) != -1; ) {
            out.write(buffer, 0, n);
            if (out.size() > 4_000_000) throw new IOException("picture too large");
        }
        return out.toByteArray();
    }
}
''')
print('downloads page rebuilt')
