import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os

class AgriMatrixIsometricGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Final Project:Stanford Code in Place(2026)")
        self.root.geometry("1250x800")
        self.root.resizable(False, False)
        self.root.configure(bg="#22401f")

        # الأبعاد الهندسية لبلاطة الـ Isometric
        self.tile_width = 100
        self.tile_height = 50
        self.grid_size = 9  

        # مركز رسم الخريطة المائلة
        self.origin_x = 450
        self.origin_y = 150

        self.level = 2  
        self.init_level_system()

        self.images = {}
        self.load_isometric_assets()
        self.setup_ui()

    def init_level_system(self):
        self.farmer_pos = [4, 4]  
        self.plants_harvested = 0   # عداد الحصاد الفعلي الفائز
        self.target_to_win = 10     # الهدف: حصاد 10 محاصيل للفوز
        self.seeds_left = 8       
        self.level_cleared = False
        
        # مصفوفة الأرضية
        self.field_data = [[0 for _ in range(self.grid_size)] for _ in range(self.grid_size)]
        
        # توزيع عشوائي أولي للمحاصيل لمطابقة شكل الصورة المشوق
        import random
        random.seed(45)  
        for r in range(self.grid_size):
            for c in range(self.grid_size):
                if (r <= 1 and c <= 1) or (r == 4 and c == 4):
                    continue
                if random.random() < 0.4:
                    # توزيع مراحل مختلفة: 1=بذرة، 2=ينمو، 3=ناضج جاهز للحصاد
                    self.field_data[r][c] = random.choice([1, 2, 3])

    def load_isometric_assets(self):
        assets = {
            "ground": "ground.png",
            "farmer": "farmer.png",
            "house": "house.png",
            "sprout": "sprout.png",
            "growing": "growing.png",
            "mature": "mature.png"
        }
        
        for key, file_name in assets.items():
            actual_path = file_name
            # حماية الكود في حال حفظت الملفات بامتداد مكرر تلقائياً مثل .png.png
            if not os.path.exists(actual_path) and os.path.exists(file_name + ".png"):
                actual_path = file_name + ".png"
                
            if os.path.exists(actual_path):
                try:
                    img = Image.open(actual_path)
                    if key == "ground":
                        size = (self.tile_width, self.tile_height)
                    elif key == "house":
                        size = (self.tile_width * 2, self.tile_height * 4)
                    elif key == "farmer":
                        size = (70, 70)
                    else:
                        size = (60, 60)
                    
                    img = img.resize(size, Image.Resampling.LANCZOS)
                    self.images[key] = ImageTk.PhotoImage(img)
                except Exception as e:
                    print(f"خطأ في معالجة {actual_path}: {e}")
                    self.images[key] = None
            else:
                self.images[key] = None

    def iso_projection(self, r, c):
        iso_x = self.origin_x + (c - r) * (self.tile_width / 2)
        iso_y = self.origin_y + (c + r) * (self.tile_height / 2)
        return iso_x, iso_y

    def setup_ui(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        self.main_frame = tk.Frame(self.root, bg="#22401f")
        self.main_frame.pack(expand=True, fill="both", padx=10, pady=10)

        # الكانفاس الأيسر لرسم الحقل المائل
        self.canvas = tk.Canvas(self.main_frame, width=820, height=750, bg="#1b3319", highlightthickness=0)
        self.canvas.pack(side=tk.LEFT, padx=5)

        # القائمة الجانبية اليمنى المطابقة للتصميم
        self.sidebar = tk.Frame(self.main_frame, bg="#d4e6d1", padx=15, pady=15, width=380)
        self.sidebar.pack(side=tk.RIGHT, fill="both", expand=True, padx=5)

        # مربع الكود التوضيحي في الأعلى
        code_frame = tk.Frame(self.sidebar, bg="#111111", padx=10, pady=10)
        code_frame.pack(fill="x", pady=5)
        code_text = ("class Farmer:\n"
                     "  def harvest_crop(self):\n"
                     "    if crop.is_mature():\n"
                     "      self.score += 1\n"
                     "      return True\n\n"
                     "\"\"\"\n"
                     "Final Project\n"
                     "Stanford Code in Place(2026)\n"
                     "\"\"\"")
        lbl_code = tk.Label(code_frame, text=code_text, font=("Consolas", 11), fg="#85c483", bg="#111111", justify=tk.LEFT)
        lbl_code.pack(anchor="w")

        # لوحة أزرار الاتجاهات الأربعة المتطابقة
        dir_frame = tk.Frame(self.sidebar, bg="#d4e6d1")
        dir_frame.pack(pady=10)

        tk.Button(dir_frame, text="Move Up", font=("Arial", 11, "bold"), width=12, bg="white", command=lambda: self.move_farmer("Up")).grid(row=0, column=0, padx=5, pady=5)
        tk.Button(dir_frame, text="⬇️Dowen", font=("Arial", 11, "bold"), width=12, bg="#5b86e5", fg="white", command=lambda: self.move_farmer("Down")).grid(row=0, column=1, padx=5, pady=5)
        tk.Button(dir_frame, text="⬅️ Move Left", font=("Arial", 11, "bold"), width=12, bg="#5b86e5", fg="white", command=lambda: self.move_farmer("Left")).grid(row=1, column=0, padx=5, pady=5)
        tk.Button(dir_frame, text="Move Right ➡️", font=("Arial", 11, "bold"), width=12, bg="#5b86e5", fg="white", command=lambda: self.move_farmer("Right")).grid(row=1, column=1, padx=5, pady=5)

        # أزرار العمليات الزراعية بعد إضافة زر الحصاد الذهبي الاحترافي
        act_frame = tk.Frame(self.sidebar, bg="#d4e6d1")
        act_frame.pack(pady=5)
        tk.Button(act_frame, text="🌱 Plant", font=("Arial", 11, "bold"), width=10, bg="white", command=self.plant_crop).grid(row=0, column=0, padx=3, pady=5)
        tk.Button(act_frame, text="💧 Water", font=("Arial", 11, "bold"), width=10, bg="white", command=self.water_crop).grid(row=0, column=1, padx=3, pady=5)
        
        # 🌾 زر الحصاد الجديد بلون برتقالي مميز لجذب الانتباه
        tk.Button(act_frame, text="🌾 Harvest", font=("Arial", 11, "bold"), width=10, bg="#ff9800", fg="white", command=self.harvest_crop).grid(row=0, column=2, padx=3, pady=5)

        # لوحة الإحصائيات السفلية الخضراء
        stats_frame = tk.Frame(self.sidebar, bg="#b8d8b4", padx=15, pady=10, relief=tk.GROOVE, bd=1)
        stats_frame.pack(fill="x", pady=10)
        
        self.lbl_level = tk.Label(stats_frame, text=f"Level: {self.level}", font=("Arial", 13, "bold"), bg="#b8d8b4", fg="#1b3319")
        self.lbl_level.pack(anchor="w")
        self.lbl_harvested = tk.Label(stats_frame, text=f"Harvested Crops: {self.plants_harvested}/{self.target_to_win}", font=("Arial", 13, "bold"), bg="#b8d8b4", fg="#1b3319")
        self.lbl_harvested.pack(anchor="w")
        self.lbl_seeds = tk.Label(stats_frame, text=f"Seeds Left: {self.seeds_left}", font=("Arial", 13, "bold"), bg="#b8d8b4", fg="#1b3319")
        self.lbl_seeds.pack(anchor="w")

        # زر إعادة التشغيل السفلي
        tk.Button(self.sidebar, text="🔄 Start/Restart Game", font=("Arial", 12, "bold"), bg="white", fg="#1b3319", command=self.reset_game).pack(fill="x", pady=10)

        self.update_display()

    def update_display(self):
        self.canvas.delete("all")
        
        # 1. رسم بلاطات الأرضية
        for r in range(self.grid_size):
            for c in range(self.grid_size):
                iso_x, iso_y = self.iso_projection(r, c)
                if r == 0 and c == 0:
                    continue  
                
                if self.images.get("ground"):
                    self.canvas.create_image(iso_x, iso_y, image=self.images["ground"])
                else:
                    points = [iso_x, iso_y - 25, iso_x + 50, iso_y, iso_x, iso_y + 25, iso_x - 50, iso_y]
                    self.canvas.create_polygon(points, fill="#5c3a21", outline="#3d2211")

        # 2. رسم العناصر فوق الأرضية
        for r in range(self.grid_size):
            for c in range(self.grid_size):
                iso_x, iso_y = self.iso_projection(r, c)
                state = self.field_data[r][c]

                if r == 0 and c == 0:
                    if self.images.get("house"):
                        self.canvas.create_image(iso_x, iso_y - 15, image=self.images["house"])
                    else:
                        self.canvas.create_rectangle(iso_x-40, iso_y-60, iso_x+40, iso_y, fill="#cd853f")
                    continue

                if state == 1 and self.images.get("sprout"):
                    self.canvas.create_image(iso_x, iso_y - 15, image=self.images["sprout"])
                elif state == 2 and self.images.get("growing"):
                    self.canvas.create_image(iso_x, iso_y - 15, image=self.images["growing"])
                elif state == 3 and self.images.get("mature"):
                    self.canvas.create_image(iso_x, iso_y - 15, image=self.images["mature"])

                if r == self.farmer_pos[0] and c == self.farmer_pos[1]:
                    if self.images.get("farmer"):
                        self.canvas.create_image(iso_x, iso_y - 25, image=self.images["farmer"])
                    else:
                        self.canvas.create_oval(iso_x-12, iso_y-30, iso_x+12, iso_y, fill="#1e90ff")

        # تحديث نصوص الأرقام والإحصائيات
        self.lbl_level.config(text=f"Level: {self.level}")
        self.lbl_harvested.config(text=f"Harvested Crops: {self.plants_harvested}/{self.target_to_win}")
        self.lbl_seeds.config(text=f"Seeds Left: {self.seeds_left}")

    def move_farmer(self, direction):
        r, c = self.farmer_pos
        if direction == "Up": r -= 1; c -= 1
        elif direction == "Down": r += 1; c += 1
        elif direction == "Left": r += 1; c -= 1
        elif direction == "Right": r -= 1; c += 1

        if 0 <= r < self.grid_size and 0 <= c < self.grid_size:
            if r == 0 and c == 0: return
            self.farmer_pos = [r, c]
            self.update_display()

    def plant_crop(self):
        r, c = self.farmer_pos
        if self.field_data[r][c] == 0 and self.seeds_left > 0:
            self.field_data[r][c] = 1
            self.seeds_left -= 1
            self.update_display()

    def water_crop(self):
        r, c = self.farmer_pos
        current_state = self.field_data[r][c]
        if 1 <= current_state < 3:
            self.field_data[r][c] += 1
            self.update_display()

    def harvest_crop(self):
        """منطق الحصاد الممتع: التحقق من نضوج المحصول وتصفير خانته وإعطاء مكافأة للاعب"""
        r, c = self.farmer_pos
        if self.field_data[r][c] == 3: # 🌽 المحصول ناضج وجاهز تماماً
            self.field_data[r][c] = 0 # إخلاء التربة لإعادة زراعتها لاحقاً
            self.plants_harvested += 1
            self.seeds_left += 2      # مكافأة تشجيعية: الحصول على بذرتين إضافيتين عند الحصاد الناجح!
            
            # التحقق من شرط الفوز بالمستوى
            if self.plants_harvested >= self.target_to_win and not self.level_cleared:
                self.level_cleared = True
                messagebox.showinfo("AgriMatrix Victory 🏆", "عمل هندسي عبقري! لقد قمت بحصاد كامل الكمية المطلوبة بنجاح 🎉")
            
            self.update_display()
        else:
            messagebox.showwarning("Harvest Failed", "لا يمكنك الحصاد هنا! إما أن الأرض فارغة أو أن النبات لم يكتمل نموه بعد 🌽")

    def reset_game(self):
        self.init_level_system()
        self.update_display()

if __name__ == "__main__":
    root = tk.Tk()
    app = AgriMatrixIsometricGame(root)
    root.mainloop()
