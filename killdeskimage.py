import os
import glob

# 削除対象のディレクトリ
target_dir = r"C:\Users\user\Desktop"

# IMG_***.* に一致するファイルを検索（サブディレクトリは対象外）
target_files = glob.glob(os.path.join(target_dir, "IMG_*.*"))

# 削除処理
for file_path in target_files:
    try:
        os.remove(file_path)
        print(f"削除しました: {file_path}")
    except Exception as e:
        print(f"削除できませんでした: {file_path} - {e}")

#print("完了しました。")
#以下　killimage

# 削除対象のディレクトリ
target_dir = r"C:\Users\user\Downloads\image"

# 拡張子PNGのファイルを再帰的に検索
png_files = glob.glob(os.path.join(target_dir, '**', '*.png'), recursive=True)

# 削除処理
for file_path in png_files:
    try:
        os.remove(file_path)
        print(f"削除しました: {file_path}")
    except Exception as e:
        print(f"削除できませんでした: {file_path} - {e}")

print("完了しました。")

