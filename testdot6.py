import pygame
import collections
import math
from tkinter import messagebox, Tk

root = Tk()
root.withdraw() 

class DoThi:
    def __init__(self):
        self.danh_sach_ke = {} 
        self.toa_do_nut = {}

    def them_nut(self, id_nut, toa_do):
        if id_nut not in self.danh_sach_ke:
            self.danh_sach_ke[id_nut] = []
            self.toa_do_nut[id_nut] = toa_do

    def them_canh(self, u, v):
        if u in self.danh_sach_ke and v in self.danh_sach_ke:
            if v not in self.danh_sach_ke[u]:
                self.danh_sach_ke[u].append(v)
                self.danh_sach_ke[v].append(u)

    def lay_danh_sach_canh(self):
        canh = []
        da_xet = set()
        for u in self.danh_sach_ke:
            for v in self.danh_sach_ke[u]:
                cap_canh = tuple(sorted((u, v)))
                if cap_canh not in da_xet:
                    canh.append(cap_canh)
                    da_xet.add(cap_canh)
        return canh

    def tinh_khoang_cach(self, u, v):
        p1, p2 = self.toa_do_nut[u], self.toa_do_nut[v]
        return math.hypot(p1[0] - p2[0], p1[1] - p2[1])

    def duyet_bfs_tung_buoc(self, bat_dau):
        if bat_dau not in self.danh_sach_ke: return
        da_tham, hang_doi = {bat_dau}, collections.deque([bat_dau])
        while hang_doi:
            u = hang_doi.popleft()
            yield u
            for v in sorted(self.danh_sach_ke[u]):
                if v not in da_tham:
                    da_tham.add(v)
                    hang_doi.append(v)

    def duyet_dfs_tung_buoc(self, bat_dau):
        if bat_dau not in self.danh_sach_ke: return
        da_tham, ngan_xep = set(), [bat_dau]
        while ngan_xep:
            u = ngan_xep.pop()
            if u not in da_tham:
                da_tham.add(u)
                yield u
                for v in sorted(self.danh_sach_ke[u], reverse=True):
                    if v not in da_tham: ngan_xep.append(v)

    def tim_duong_ngan_nhat(self, bat_dau, ket_thuc):
        if bat_dau not in self.danh_sach_ke or ket_thuc not in self.danh_sach_ke: return []
        hang_doi, da_tham = collections.deque([[bat_dau]]), {bat_dau}
        while hang_doi:
            duong_di = hang_doi.popleft()
            nut = duong_di[-1]
            if nut == ket_thuc: return duong_di
            for lang_gieng in self.danh_sach_ke[nut]:
                if lang_gieng not in da_tham:
                    da_tham.add(lang_gieng)
                    hang_doi.append(duong_di + [lang_gieng])
        return []

    def kiem_tra_do_thi_hai_phia(self):
        mau_sac = {}
        for nut in self.danh_sach_ke:
            if nut not in mau_sac:
                hang_doi, mau_sac[nut] = collections.deque([nut]), 0
                while hang_doi:
                    u = hang_doi.popleft()
                    for v in self.danh_sach_ke[u]:
                        if v not in mau_sac:
                            mau_sac[v] = 1 - mau_sac[u]
                            hang_doi.append(v)
                        elif mau_sac[v] == mau_sac[u]: return False, {}
        return True, mau_sac

    def thuat_toan_kruskal(self):
        canh = [(self.tinh_khoang_cach(u, v), u, v) for u, v in self.lay_danh_sach_canh()]
        canh.sort()
        cha = {n: n for n in self.danh_sach_ke}
        def tim_goc(i):
            if cha[i] == i: return i
            return tim_goc(cha[i])
        mst = []
        for w, u, v in canh:
            goc_u, goc_v = tim_goc(u), tim_goc(v)
            if goc_u != goc_v:
                mst.append(tuple(sorted((u, v))))
                cha[goc_u] = goc_v
        return mst

    def thuat_toan_prim(self):
        if not self.danh_sach_ke: return []
        bat_dau = list(self.danh_sach_ke.keys())[0]
        da_tham, mst = {bat_dau}, []
        while len(da_tham) < len(self.danh_sach_ke):
            canh_chon = []
            for u in da_tham:
                for v in self.danh_sach_ke[u]:
                    if v not in da_tham: canh_chon.append((self.tinh_khoang_cach(u, v), u, v))
            if not canh_chon: break
            w, u, v = min(canh_chon)
            mst.append(tuple(sorted((u, v))))
            da_tham.add(v)
        return mst

def chay_ung_dung():
    pygame.init()
    screen = pygame.display.set_mode((1150, 750))
    pygame.display.set_caption("PHAN MEM TRUC QUAN HOA DO THI - GRAPH VISUALIZER PRO")
    font = pygame.font.SysFont("Arial", 14, bold=True)
    
    g = DoThi()
    so_nut, nut_chon = 0, None
    nut_kq, canh_kq = [], []
    che_do, bo_phat = "BINH_THUONG", None
    mau_hai_phia = {}

    chay = True
    while chay:
        screen.fill((255, 255, 255))
        
        pygame.draw.rect(screen, (245, 245, 245), (800, 50, 330, 250))
        screen.blit(font.render("DANH SACH KE:", True, (0, 0, 200)), (810, 60))
        for i, (nut, hang_xom) in enumerate(g.danh_sach_ke.items()):
            if i < 10: screen.blit(font.render(f"Nut {nut}: {hang_xom}", True, (60, 60, 60)), (810, 85 + i*22))

        pygame.draw.rect(screen, (245, 245, 245), (800, 320, 330, 250))
        screen.blit(font.render("DANH SACH CANH:", True, (0, 0, 200)), (810, 330))
        for i, canh in enumerate(g.lay_danh_sach_canh()):
            if i < 10: screen.blit(font.render(f"Canh {i}: {canh}", True, (60, 60, 60)), (810, 355 + i*22))

        status_txt = f"Che do: {che_do} | So nut: {so_nut} | Dang chon: {nut_chon}"
        screen.blit(font.render(status_txt, True, (200, 0, 0)), (10, 10))
        
        huong_dan = [
            "Chuot trai: Them Dinh | Chuot phai: Chon Dinh / Noi Canh",
            "B: Duyet BFS | D: Duyet DFS | SPACE: Buoc tiep theo (BFS/DFS)",
            "S: Tim duong ngan nhat (Tu nut 0 -> Nut chon mau den)",
            "K: Kruskal (MST) | P: Prim (MST) | T: Kiem tra Do thi hai phia",
            "E: Tim chu trinh Eulerian | F: Luong cuc dai (Tu 0 -> Nut chon)",
            "N: Che do Binh thuong | R: Xoa het"
        ]
        for i, t in enumerate(huong_dan): screen.blit(font.render(t, True, (50,50,50)), (10, 35 + i*20))

        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                chay = False
            
            if ev.type == pygame.MOUSEBUTTONDOWN:
                if ev.button == 1: 
                    g.them_nut(so_nut, ev.pos)
                    so_nut += 1
                if ev.button == 3: 
                    for nid, npos in g.toa_do_nut.items():
                        if math.hypot(npos[0]-ev.pos[0], npos[1]-ev.pos[1]) < 20:
                            if nut_chon is None: nut_chon = nid
                            else: 
                                g.them_canh(nut_chon, nid)
                                nut_chon = None

            if ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_n:
                    che_do, nut_kq, canh_kq, mau_hai_phia = "BINH_THUONG", [], [], {}
                    bo_phat = None
                
                if ev.key == pygame.K_b and so_nut > 0:
                    che_do, nut_kq = "BFS", []
                    bo_phat = g.duyet_bfs_tung_buoc(0)
                
                if ev.key == pygame.K_d and so_nut > 0:
                    che_do, nut_kq = "DFS", []
                    bo_phat = g.duyet_dfs_tung_buoc(0)

                if ev.key == pygame.K_SPACE and bo_phat:
                    try: nut_kq.append(next(bo_phat))
                    except StopIteration: bo_phat = None

                if ev.key == pygame.K_s and nut_chon is not None:
                    duong = g.tim_duong_ngan_nhat(0, nut_chon)
                    if duong: che_do, nut_kq = "DUONG_NGAN_NHAT", duong
                    else: messagebox.showinfo("Thong bao", "Khong tim thay duong di!")

                if ev.key == pygame.K_k:
                    canh_kq = g.thuat_toan_kruskal()
                    che_do = "MST (KRUSKAL)"
                
                if ev.key == pygame.K_p:
                    canh_kq = g.thuat_toan_prim()
                    che_do = "MST (PRIM)"

                if ev.key == pygame.K_t:
                    la_hai_phia, mau = g.kiem_tra_do_thi_hai_phia()
                    if la_hai_phia: che_do, mau_hai_phia = "HAI_PHIA", mau
                    else: messagebox.showwarning("Ket qua", "Day khong phai do thi hai phia!")

                if ev.key == pygame.K_r:
                    g = DoThi()
                    so_nut, nut_chon, nut_kq, canh_kq = 0, None, [], []
                    che_do, mau_hai_phia, bo_phat = "BINH_THUONG", {}, None

        for u, v in g.lay_danh_sach_canh():
            mau, day = (210, 210, 210), 1
            cap_canh = tuple(sorted((u, v)))
            if che_do.startswith("MST") and cap_canh in canh_kq:
                mau, day = (0, 150, 0), 4 
            elif che_do == "DUONG_NGAN_NHAT" and u in nut_kq and v in nut_kq:
                idx_u, idx_v = nut_kq.index(u), nut_kq.index(v)
                if abs(idx_u - idx_v) == 1:
                    mau, day = (255, 0, 0), 4 
            pygame.draw.line(screen, mau, g.toa_do_nut[u], g.toa_do_nut[v], day)
        
        for nid, npos in g.toa_do_nut.items():
            mau = (120, 120, 120) 
            if che_do == "HAI_PHIA" and nid in mau_hai_phia:
                mau = (0, 200, 0) if mau_hai_phia[nid] == 0 else (0, 0, 255)
            elif nid in nut_kq:
                mau = (255, 0, 0) if che_do == "DUONG_NGAN_NHAT" else (255, 140, 0)
            if nid == nut_chon: mau = (0, 0, 0) 
            
            pygame.draw.circle(screen, mau, npos, 16)
            screen.blit(font.render(str(nid), True, (255, 255, 255)), (npos[0]-6, npos[1]-10))

        pygame.display.flip()
    
    pygame.quit()

if __name__ == "__main__":
    chay_ung_dung()