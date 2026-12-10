import pathlib, unittest, types, json
p = pathlib.Path(__file__).resolve().parents[1] / 'WiFi_Network_Inspector_0.7.0.dolphyplugin'
ns={'BasePlugin': type('BasePlugin',(),{'add_module':lambda self,**k:None})}
exec(compile(p.read_text(encoding='utf-8'),str(p),'exec'),ns)

def sample(ssid,bssid,frequency,level):
    return dict(SSID=ssid,BSSID=bssid,frequency=frequency,level=level,capabilities='[ESS]')

class Tests(unittest.TestCase):
    def test_channels(self):
        for f,c in [(2412,1),(2447,8),(2462,11),(2484,14),(5180,36),(5955,1),(5935,2)]:
            self.assertEqual(ns['channel'](f),c)
    def test_groups_and_counts(self):
        raw=[sample('A','11:22:33:44:55:01',2412,-45),sample('A','11:22:33:44:55:02',2412,-70),sample('B','11:22:33:44:55:03',5955,-60),sample('A','11:22:33:44:55:01',2412,-50)]
        g=ns['parse_scan'](raw); self.assertEqual(len(g),2)
        stats=ns['channel_stats'](g); self.assertEqual(len(stats),2)
        self.assertEqual(stats[0]['count'],2);self.assertEqual(stats[0]['strong'],1);self.assertEqual(stats[0]['peak'],-45)
        self.assertEqual(stats[1]['band'],'6 ГГц')
    def test_empty(self):
        self.assertEqual(ns['channel_stats']([]),[])
        self.assertIn('<svg',ns['rssi_svg']([]))
    def test_graph_gaps(self):
        svg=ns['rssi_svg']([(0,-50),(1,None),(2,-70),(3,-72)])
        self.assertEqual(svg.count('<circle'),3)
        self.assertEqual(svg.count('stroke="#64e3af"'),1)
    def test_sparkline(self):
        self.assertEqual(ns['sparkline']([(0,-110),(1,None),(2,-30)]),'▁·█')
    def test_attempts_independent(self):
        x=ns['WiFiPortalInspector']();x.on_plugin_load();x._target='A';x._new_attempt('normal');x._record('ssid','A');x._trace_rows('first',True);x._archive_attempt();x._new_attempt('failed');x._trace_rows('failed',True);x._archive_attempt();x._archive_attempt()
        self.assertEqual(len(x._history),2); self.assertNotEqual(x._history[0]['attempt']['id'],x._history[1]['attempt']['id']);self.assertEqual(x._history[0]['attempt']['ssid'],'A'); self.assertNotIn('ssid',x._history[1]['attempt']);self.assertIn('first',str(x._history[0]['trace']));json.dumps(x._history)
    def test_history_bound(self):
        x=ns['WiFiPortalInspector']();x.on_plugin_load()
        for i in range(35):x._new_attempt(str(i));x._archive_attempt()
        self.assertEqual(len(x._history),30);self.assertEqual(x._history[0]['attempt']['method'],'5')
    def test_ui_pages(self):
        class UI:
            def __getattr__(self,k):return lambda *a,**kw:(k,a,kw)
        x=ns['WiFiPortalInspector']();x.on_plugin_load();x._initial_read=True
        x._networks=ns['parse_scan']([sample('A','11:22:33:44:55:01',2412,-45)]);x._select(x._networks[0]['key'])
        for page in range(1,7):
            x._page=page;self.assertEqual(x.screen_main(UI(),object(),{})[0],'scaffold')
    def test_http(self):
        self.assertIn('204',ns['classify_http'](204,None)[0]); self.assertEqual(ns['classify_http'](302,'https://portal.example/login?token=secret')[1],'https://portal.example')
