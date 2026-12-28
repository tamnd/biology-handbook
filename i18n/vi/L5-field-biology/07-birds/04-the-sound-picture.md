---
title: Ảnh phổ âm thanh
source: content/L5-field-biology/07-birds/04-the-sound-picture.md
source_hash: "06dfd8c5"
translator: agent:l5-ch07
reviewed_by: ""
---

Hai người đứng dưới cùng một cái cây và cãi nhau. "Cuối câu nó đi lên." "Không, nó đi xuống." Rồi một người mở một ứng dụng vẽ từng âm thanh ngay khi nghe thấy. Con chim kêu lần nữa, và nốt ấy hiện trên màn hình: một nét ngắn đậm đi lên.

## Ba hướng

::: definition def:l5-07-sound-picture (Ảnh phổ âm thanh) {lean="none: a definition in words; no formal statement is made"}
Một **ảnh phổ âm thanh** là hình vẽ của một âm thanh, trong đó thời gian chạy theo chiều ngang, cao độ chạy từ dưới lên, và nét đậm hơn nghĩa là âm to hơn. Tên kĩ thuật của nó trong tiếng Anh là spectrogram.
:::

[Cao độ]{.idx} của một âm phụ thuộc vào số lần không khí dao động trong một giây. Một dao động trong một giây là một héc, và một nghìn là một kilôhéc, \qty{1}{kHz}. Một nốt \qty{4}{kHz} là 4 000 dao động trong một giây. Một nốt thuần, đều ở \qty{4}{kHz} cho một đường nằm ngang ở độ cao 4. @fig:l5-07-picture-strip có một trường hợp khó hơn, một tiếng huýt đi lên.

::: mechanism mech:l5-07-from-sound-to-picture (Từ âm thanh đến ảnh phổ của nó) {lean="none: steps of a computation told in words"}
1. Micrô cho một làn sóng: sức đẩy của không khí ở từng thời điểm.
2. Chương trình cắt ra một mẩu ngắn, ví dụ hai phần trăm giây.
3. Nó tính xem trong mẩu này có những cao độ nào, và mỗi cao độ mạnh đến đâu.
4. Nó đổi các độ mạnh thành một cột ô vuông, đậm là mạnh.
5. Nó dịch đi một chút và làm lại y như thế. Mọi cột đặt cạnh nhau là bức ảnh phổ.

::: figure fig:l5-07-picture-strip {fig=l5-07-picture-strip width=1 alt="Năm bước. 1, một làn sóng có các dao động ngày càng sát nhau: âm thanh của một tiếng huýt đi lên. 2, một mẩu ngắn ở giữa làn sóng được đánh dấu đỏ. 3, các vạch chỉ độ mạnh của từng cao độ, cao độ thấp ở dưới: một vạch dài. 4, chính các vạch ấy đổi thành một cột ô vuông, đậm ở chỗ vạch dài. 5, nhiều cột cạnh nhau cho thấy một đường đậm đi lên."}
Năm bước, tính cho một tiếng huýt đi lên. Không con chim nào được ghi âm cho hình này: làn sóng được tạo bằng phép tính.
:::
:::

::: example ex:l5-07-how-long-a-piece (Mẩu dài thì nhoè, mẩu ngắn cũng nhoè)
Một mẩu dài \qty{0.02}{s} phân biệt được hai cao độ khi chúng cách nhau khoảng $1/0.02 = 50$ héc. Một con tiêu liêu hót tới 40 nốt trong một giây [@adwwren], nên một nốt cùng quãng nghỉ của nó kéo dài $1/40 = 0.025$ giây. Mẩu 0,02 giây ngắn hơn thế, và các nốt tách rời nhau.

Hãy lấy một mẩu \qty{0.1}{s}. Giờ thì phân biệt được các cao độ cách nhau \qty{10}{Hz}, vì $1/0.1 = 10$. Nhưng mỗi mẩu chứa $0.1/0.025 = 4$ nốt, và chuỗi rung thành một dải xám. Nét về cao độ thì nhoè về thời gian.
:::

## Cách đọc

Hãy đọc các trục trước: bao nhiêu giây, lên đến cao độ nào? Rồi tìm các hình, và thử chúng trên @fig:l5-07-three-pictures.

| Hình | Âm thanh |
| --- | --- |
| đường mảnh nằm ngang | một tiếng huýt đều |
| đường đi lên hoặc đi xuống | một tiếng huýt cao dần hoặc thấp dần |
| nét mảnh thẳng đứng | một tiếng tách |
| nhiều nét giống nhau thành hàng | một chuỗi rung |
| các đường xếp chồng như bậc thang | một nốt khàn hoặc nghe như qua mũi |
| đám xám không có mép | gió, xe cộ, mưa |
| dải đậm kéo dài nhiều phút | thường là côn trùng |

::: figure fig:l5-07-three-pictures {fig=l5-07-three-pictures width=1 alt="Ba sơ đồ có cùng các trục: thời gian từ 0 đến 5 giây theo chiều ngang, cao độ từ 0 đến 8 kilôhéc theo chiều dọc. (a) Cu gáy: vài nét dày ở sát đáy, gần 1 kilôhéc hoặc thấp hơn. (b) Bạc má lớn: mười cặp nốt, nốt đầu của mỗi cặp gần 5 kilôhéc và nốt sau gần 4. (c) Tiêu liêu: một hàng dày các nét dốc giữa 3 và 8 kilôhéc chia thành sáu khối, với một khối tiếng tách mảnh trước chuỗi rung cuối."}
Ba sơ đồ, do chúng tôi vẽ theo các mô tả đã công bố, không có bản ghi âm nào và không thể hiện độ to. Cao độ và nhịp theo các nguồn trong bài. Thời điểm các nốt của cu gáy và vị trí từng nét của tiêu liêu là chúng tôi đoán.
:::

Ba tiếng hót không có gì giống nhau. Tiếng gù của cu gáy nằm giữa 0,4 và \qty{1.1}{kHz} [@shieh2016]. Bạc má lớn có những cặp nốt. Nốt đầu gần 4,5 đến \qty{5}{kHz} và nốt sau gần 3,5 đến \qty{4.5}{kHz}, khoảng nửa giây một cặp [@hailsgreattit]. Tiêu liêu dồn hết chuỗi rung này đến chuỗi rung khác vào khoảng năm giây [@hailswren], quanh một cao độ trung bình khoảng \qty{5.5}{kHz} [@adwwren]. Nhìn một lần là bạn nói được đó là con nào trong ba con, dù bạn chưa nghe con nào.

Ảnh phổ cũng cho biết vì sao bạn bỏ sót chim. Dàn ve ở Hồng Kông lấp đầy khoảng 2 đến \qty{8}{kHz} [@to2021], đúng chỗ phần lớn các loài chim nhỏ hót.

## Các ảnh phổ đã cho thấy gì

::: evidence ev:l5-07-city-tits (Cùng một loài, tiếng hót cao hơn)
*Câu hỏi.* Bạc má lớn ở những thành phố ồn ào có hót ở cao độ khác với bạc má lớn ở vùng quê yên tĩnh không?

*Phương pháp.* Emily Mockford và Rupert Marshall ghi âm các con trống ở 20 nơi tại Vương quốc Anh, trong thành phố và gần đó. Họ đo cao độ thấp nhất của các tiếng hót trên ảnh phổ [@mockford2009].

*Đối chứng.* Mỗi thành phố có một nơi yên tĩnh ở vùng quê đi cặp với nó. Độ ồn trung bình là 57 đêxiben trong thành phố và 43 ở vùng quê.

*Kết quả.* Trong thành phố cao độ thấp nhất cao hơn khoảng \qty{0.48}{kHz}.

*Loại trừ.* Kết quả loại trừ ý nghĩ rằng bạc má lớn có một cao độ cố định để bạn dựa vào đó mà gọi tên.

*Còn bỏ ngỏ.* Phép so sánh không cho thấy điều gì trong thành phố làm tiếng hót cao hơn. Hót to cũng có thể làm cao độ tăng lên.
:::

Vậy ảnh phổ gọi tên một con chim nhờ khuôn mẫu, còn cao độ chỉ cho một khoảng. Ở Hồng Kông, tiếng hót của chích bông đuôi dài bắt đầu gần \qty{2.3}{kHz} ở rìa thành phố và gần \qty{2.9}{kHz} ở bên trong [@to2021]. Tiếng *chi-úp* vẫn là tiếng *chi-úp*.

::: simulation sim:l5-07-songpicture (Ba âm thanh không do con chim nào tạo ra) {sim=songpicture}
Chương trình tạo ba âm thanh dài một giây bằng phép tính: một nốt ngang ở \qty{4}{kHz}, một tiếng huýt đi lên từ 2,5 đến 5,5 kHz, và một chuỗi láy gồm mười hai nốt đi xuống. Nó cắt mỗi âm thanh thành những mẩu 16 mili giây, tìm các cao độ có trong từng mẩu, rồi đặt các mẩu cạnh nhau thành những cột. Nốt ngang cho một đường ở \qty{4}{kHz}, tiếng huýt cho một đường dốc, còn chuỗi láy cho mười hai nét.

*Điều nó bỏ qua.* Gió, xe cộ, tiếng vọng và những con chim khác. Chuỗi láy là một khuôn mẫu bịa ra, không thuộc về loài nào.

*Điều nên thay đổi.* `-window 2048` cắt những mẩu dài hơn, 64 mili giây. Đường của nốt ngang mảnh đi, nhưng mười hai nốt của chuỗi láy dính thành một. Tiếng hót vẫn thế, chỉ bức ảnh là khác.
:::

**Mười phút.** Lấy một ứng dụng hoặc chương trình miễn phí có hiện ảnh phổ. Huýt một nốt ngang, rồi một nốt đi lên, rồi vỗ tay. Tìm ba dấu ấy. Nói tên mình: các đường xếp chồng là giọng của bạn. Rồi để nó nghe bên cửa sổ một phút, và ghi ra giấy đâu là chim, đâu là xe cộ và đâu là thứ bạn không biết. Đừng ghi âm lời nói của người khác.

::: check chk:l5-07-read-it
Một ảnh phổ cho thấy: trước hết là một đường ngang ở \qty{3}{kHz} trong một giây, rồi một quãng trống, rồi mười nét mảnh thẳng đứng trong một giây. Hãy tả âm thanh ấy bằng lời.
:::

::: check chk:l5-07-two-birds
Trong một ảnh phổ, một hàng nét đi xuống gần \qty{5}{kHz} và những nét dày gần \qty{0.7}{kHz} nằm trên dưới nhau ở cùng thời điểm. Có thể có bao nhiêu con chim đang hót, và vì sao tai khó nghe ra điều này?
:::
