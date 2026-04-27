import time
from atproto import Client

HANDLE = "becaecosystem.bsky.social"
APP_PASSWORD = "2222-1111-0000-1111"

client = Client()

def yildirim_infaz():
    try:
        client.login(HANDLE, APP_PASSWORD)
        print("⚡ V5.1 YILDIRIM İNFAZ AKTİF! Bildirimler taranıyor...")
        
        while True:
            try:
                # Bildirimleri en tepeden yakala (En hızlı veri buradadır)
                notes = client.app.bsky.notification.list_notifications()
                
                for note in notes.notifications:
                    # Sadece okunmamış veya yeni gelen cevapları kontrol et
                    if note.reason in ['reply', 'mention'] and not note.is_read:
                        author = note.author
                        
                        if author.handle != HANDLE:
                            print(f"💀 PİÇ BİLDİRİMLERDE KISTIRILDI: @{author.handle}")
                            
                            # ANINDA ENGELLE
                            client.app.bsky.graph.block.create(
                                repo=client.me.did,
                                record={
                                    "subject": author.did,
                                    "createdAt": client.get_current_time_iso(),
                                }
                            )
                            # Bildirimi okundu işaretle ki tekrar uğraşmasın
                            client.app.bsky.notification.update_seen({"seenAt": client.get_current_time_iso()})
                            print(f"🚫 @{author.handle} SİSTEMDEN ATILDI.")

            except Exception as e:
                # Hata ne olursa olsun devam et
                pass
            
            time.sleep(1) # Saniyede bir bildirim kutusunu sars

    except Exception as e:
        print(f"❌ Giriş Hatası: {e}")

if __name__ == "__main__":
    yildirim_infaz()n