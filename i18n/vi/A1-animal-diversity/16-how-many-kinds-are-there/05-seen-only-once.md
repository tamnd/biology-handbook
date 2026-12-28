---
title: Chỉ thấy một lần
source: content/A1-animal-diversity/16-how-many-kinds-are-there/05-seen-only-once.md
source_hash: "3c0953f9"
translator: agent:a1-ch16
reviewed_by: ""
---

Năm 2008 các nhà sinh thái học đặt bẫy bắt những con vật nhỏ trên mặt đất ở Harvard Forest, một khu rừng ở đông bắc Hoa Kì. Ở hai ô đất, các cây thiết sam đã bị làm cho chết đứng. Tháng 5 họ tìm thấy ở đó 34 loài nhện trưởng thành. Mười bốn trong 34 loài chỉ đến một lần: mỗi loài đúng một con nhện [@hf177].

Hãy nghĩ đến một bữa tiệc. Bạn gặp 34 vị khách trong một giờ. Nếu bạn chạm mặt mỗi người năm lần, bạn đã gặp hết mọi người. Nếu một nửa số họ bạn chỉ gặp một lần, chắc chắn còn nhiều người nữa ở các phòng khác. Những thứ chỉ được thấy một lần kể cho ta về những thứ chưa hề được thấy.

## Một túi hạt cườm

Hãy làm cho câu hỏi nhỏ lại. Một người bạn đã đổ vào túi những hạt cườm có nhiều màu. Bạn không được nhìn vào. Bạn rút một hạt, ghi màu của nó rồi bỏ lại, 30 lần. Trong túi có bao nhiêu màu?

::: example ex:a1-16-bag-of-beads (Ba mươi hạt cườm)
Đây là một trường hợp với số liệu tự đặt. Bạn thấy 12 màu. Bốn màu xuất hiện một lần, ba màu hai lần, và các màu khác nhiều lần hơn.

*Quy tắc.* Lấy số màu thấy một lần nhân với chính nó. Chia cho hai lần số màu thấy hai lần.
$$ \frac{4 \times 4}{2 \times 3} = 2.7 $$

*Câu trả lời.* Vậy có lẽ khoảng ba màu đã bị bỏ sót, và trong túi có khoảng $12 + 3 = 15$ màu hoặc hơn.

*Mở túi ra.* Nó có 20 màu. Quy tắc đến gần hơn phép đếm trơn, mà vẫn còn thấp. Đó là thói quen của nó, như bạn sẽ thấy.
:::

@fig:a1-16-beads cho thấy ba mươi lần rút.

::: figure fig:a1-16-beads {fig=a1-16-beads width=1 alt="Hai khung. Khung a, cái túi: một túi vải với vài hạt cườm cạnh miệng túi. Khung b, 30 lần rút: 12 cột hạt cườm, xếp theo số lần mỗi màu xuất hiện. Một cột có 6 hạt, hai cột có 4, hai cột có 3, ba cột có 2 và bốn cột có 1. Một dấu ngoặc dưới ba cột hai hạt ghi thấy hai lần: 3, và một dấu ngoặc dưới bốn cột một hạt ghi thấy một lần: 4. Bên phải là những vòng rỗng với nhãn chưa thấy: ít nhất khoảng 3."}
(a) Bạn rút từ một cái túi mà không nhìn. (b) Ba mươi lần rút, xếp theo dấu; mỗi dấu thay cho một màu. Các cột chỉ có một hạt cho biết còn bao nhiêu thứ đang ẩn. Số liệu tự đặt.
:::

Anne Chao công bố quy tắc này năm 1984 [@chao1984]. Nó không cần máy tính. Các nhà sinh học dùng nó cho nhện, bướm đêm, các từ trong một cuốn sách, và vi khuẩn trong ruột [@chao2017].

## Vì sao nó đúng?

Hãy ném 100 quả bóng vào 100 cái hộp, sao cho mỗi quả rơi vào hộp nào cũng với cùng một cơ hội. Không ai nhắm. Sau đó khoảng 37 hộp trống, khoảng 37 hộp có một quả, khoảng 18 hộp có hai quả, và số ít hộp cuối cùng có nhiều hơn. Bây giờ giả sử bạn chỉ được thấy những hộp có bóng. Hãy đưa 37 và 18 vào quy tắc: $37 \times 37 / (2 \times 18) = 38$. Con số ấy gần bằng 37 cái hộp trống mà bạn không được thấy.

::: model mod:a1-16-boxes (Quy tắc coi những gì là đúng) {lean="none: an estimator that is quoted from its source, not derived here"}
*Giả định.*

1. Loài nào cũng dễ bị bắt như nhau.
2. Lần bắt này không làm thay đổi lần bắt sau.
3. Cái túi giữ nguyên trong lúc bạn rút: không loài nào vào thêm hay đi ra.
4. Bạn phân biệt được các loài mà không nhầm.

*Kết quả.* Nếu trung bình mỗi loài được gặp $m$ lần, thì số loài không được thấy, được thấy một lần và hai lần tỉ lệ với nhau như $1$, $m$ và $m \times m / 2$. Bình phương của số ở giữa, chia cho hai lần số cuối, trả lại số đầu.

*Chỗ nó thất bại.* Trong tự nhiên giả định 1 sai: có loài phổ biến và có loài hiếm. Khi đó số loài còn ẩn nhiều hơn quy tắc nói. Vậy câu trả lời của nó là một *giới hạn dưới*: "ít nhất khoảng chừng này".
:::

Một con số mà ta biết là quá thấp vẫn có ích. Nó nói rằng mẻ bắt chưa đủ, và ít nhất thiếu bao nhiêu.

## Thử với nhện thật

Muốn kiểm tra tốt một quy tắc như thế, ta cần một đợt bắt có phần tiếp theo. Nhện ở Harvard Forest cho ta điều đó, vì nhóm đã trở lại vào tháng 7 và tháng 9. Chúng tôi đếm nhện trưởng thành của hai ô đất từ bảng dữ liệu mở [@hf177]. Chúng tôi bỏ ra 985 con non, vì nhiều nhện non không thể gọi tên được.

| Đến hết | Số nhện | Số loài | Thấy một lần | Thấy hai lần | Bỏ sót, ít nhất | Tổng số loài, ít nhất |
| --- | --- | --- | --- | --- | --- | --- |
| Tháng 5 | 297 | 34 | 14 | 5 | 20 | 54 |
| Tháng 7 | 415 | 38 | 15 | 6 | 19 | 57 |
| Tháng 9 | 617 | 47 | 17 | 5 | 29 | 76 |

::: evidence ev:a1-16-spiders-foretold (Quy tắc đã báo trước những loài nhện chưa thấy)
*Câu hỏi.* Số loài chỉ được thấy một lần có thật sự cho biết rằng có loài bị bỏ sót không?

*Phương pháp.* Lấy riêng mẻ bắt tháng 5 từ bảng dữ liệu mở [@hf177] và tính theo quy tắc: $14 \times 14 / (2 \times 5) = 19.6$. Nó nói rằng ít nhất khoảng 20 loài đã bị bỏ sót. Rồi nhìn các mẻ bắt tháng 7 và tháng 9 ở cùng những ô đất ấy.

*Đối chứng.* Các mẻ bắt sau không tham gia vào phép tính. Chúng có thể khớp hoặc không khớp.

*Kết quả.* Đến tháng 9 có thêm 13 loài xuất hiện, vậy 34 loài của tháng 5 quả thật chưa phải là tất cả. Ước tính không giảm khi chúng đến. Nó tăng từ 54 lên 76.

*Loại trừ.* Rằng bẫy tháng 5 đã bắt được gần hết.

*Còn bỏ ngỏ.* Nhện trưởng thành vào những lúc khác nhau. Một loài còn là trứng vào tháng 5 thì không thể bị bắt dưới dạng nhện trưởng thành, nên giả định 3 không đúng, và một số loài mới chỉ mới theo nghĩa này.
:::

Đây là câu trả lời cho dự đoán thứ hai. Với 47 loài và 17 loài trong đó chỉ được thấy một lần, bạn có thể nói: còn ít nhất 29 loài nữa, nếu bạn chấp nhận các giả định. Loài nhện phổ biến nhất, *Ceratinella brunnea*, xuất hiện 113 lần, vậy các loài còn xa mới bằng nhau. Con số thật có lẽ còn cao hơn nữa.

Cũng phép tính ấy đứng sau số côn trùng của Costa Rica ở mục trước. Một nhóm ong nhỏ có 1 414 loài trong bẫy, và 403 loài trong đó chỉ đến một lần [@colwell2026].

::: lab lab:a1-16-beads-in-a-bag (Bạn đã bỏ sót bao nhiêu màu?) {kind=home kit=kitchen hazard=1 minutes=60 days=1 replicates=3 people=none control="cái túi thứ hai có cùng các màu, với số hạt bằng nhau ở mỗi màu"}
*Câu hỏi.* Quy tắc đến gần con số mà bạn của bạn biết được bao nhiêu?

*Dự đoán của bạn.* Với một cái túi 20 màu, có màu nhiều và có màu hiếm, sau 30 lần rút quy tắc sẽ cho kết quả quá thấp, đúng hay quá cao?

::: safety
Hạt nhỏ có thể làm trẻ nhỏ bị hóc và ngạt thở. Hãy để chúng xa trẻ dưới ba tuổi và thú nuôi, và nhặt hết những hạt rơi. Cúc áo và hạt đậu cũng nguy hiểm như thế.
:::

*Bạn cần.* Bộ 0, từ nhà bếp: hai cái túi không nhìn xuyên qua được, hạt cườm, cúc áo hoặc mẩu giấy gấp có 20 màu hoặc 20 từ khác nhau, giấy và một cây bút.

*Các bước.*

1. Người bạn đổ đầy túi A, túi thử: 5 màu mỗi màu mười hạt, 5 màu mỗi màu bốn hạt và 10 màu mỗi màu một hạt.
2. Người bạn đổ đầy túi B, túi đối chứng: 20 màu, mỗi màu bốn hạt. Bạn không được biết túi nào là túi nào.
3. Rút một hạt từ túi mà không nhìn, ghi màu của nó, rồi bỏ lại. Lắc túi. Làm thế 30 lần.
4. Đếm số màu, số màu thấy một lần và số màu thấy hai lần. Tính theo quy tắc. Nếu không màu nào đến hai lần, hãy rút tiếp cho đến khi có một màu như thế.
5. Rút thêm 30 lần và tính lại với cả 60.
6. Làm các bước 3 đến 5 ba lần với mỗi túi. Rồi để người bạn nói cho bạn sự thật.

*Từ các số đếm đến một câu trả lời.* Với mỗi lượt hãy viết ba con số: số màu đã thấy, kết quả của quy tắc, và số thật là 20. Lấy trung bình của ba lượt. Khoảng cách giữa túi A và túi B cho thấy những màu hiếm gây ra điều gì.

*Điều gì có thể sai.* Các hạt to nhỏ khác nhau có thể bị ngón tay nhận ra. Khi ít màu được thấy hai lần, quy tắc nhảy lung tung, vì nó chia cho một số nhỏ. Một lượt riêng lẻ có thể lệch nhiều.

*Tiếp theo.* Điều gì xảy ra nếu bạn coi hai màu gần giống nhau là một? Giả định nào bị phá vỡ, và nó gợi cho bạn nhớ đến những con vật nào của chương này?
:::

::: check chk:a1-16-all-seen-often
Một người xem chim đã thấy 60 loài trong một công viên, mỗi loài ít nhất năm lần. Quy tắc nói gì? Danh sách của công viên có chắc chắn đầy đủ không?
:::

::: check chk:a1-16-young-spiders
Giả sử chúng tôi đã đếm những con nhện non không gọi được tên như những loài riêng. Điều đó sẽ làm gì với số loài thấy một lần, và với ước tính?
:::

Một cái bẫy bắt những gì đi qua. Con người thì thấy những gì mình tìm. Mục tiếp theo lật ngược câu hỏi và hỏi một đống bản ghi kể gì về chính chúng ta.
