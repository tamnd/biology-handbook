---
title: Bài tập
source: content/L5-field-biology/13-counting-what-hides/exercises.md
source_hash: "48b771d5"
translator: agent:l5-ch13
reviewed_by: ""
---

Hãy hỏi trước: cái gì đã được đánh dấu, lần bắt thứ hai là gì, và điều gì được coi là đúng sẵn?

::: exercise exr:l5-13-name-the-leak {level=1 kind=context}
Giả định nào trong bốn giả định của @mod:l5-13-closed-jar bị vỡ, nếu có?

1. "Hai chấm sơn đã bong ra trong mưa."
2. "Những con chuột có dấu đã học được rằng trong bẫy có yến mạch."
3. "Giữa hai lần bắt, một trận lụt mở cái ao ra sông."
4. "Cua lớn vào lưới thường xuyên hơn hẳn cua nhỏ."
5. "Lần bắt thứ hai lớn hơn lần thứ nhất."
:::

::: exercise exr:l5-13-high-or-low {level=1 kind=context}
Quá cao, quá thấp hay đúng cho ngày của lần bắt thứ nhất?

1. Một phần ba số bọ cánh cứng chết giữa hai lần bắt, có dấu và không dấu như nhau.
2. Những con bọ có dấu bị yếu và phần lớn chết, còn những con khác sống.
3. Nhiều con bọ non nở ra giữa hai lần bắt.
4. Lần bắt thứ hai được làm ở đúng cái góc nơi những con có dấu được thả.
:::

::: exercise exr:l5-13-chapman-by-hand {level=1 kind=computation}
Một lớp đánh dấu 60 con ốc sên trong vườn. Hai ngày sau lớp tìm thấy 45 con, và 9 con trong đó mang dấu. Số liệu tự đặt.

1. Tính ước lượng bằng quy tắc đơn giản và bằng quy tắc Chapman.
2. Tính sai số chuẩn $S$ và khoảng thô.
:::

::: exercise exr:l5-13-read-the-bars {level=1 kind=data}
Dùng @fig:l5-13-handfuls. Cái lọ có 200 hạt cườm, 50 hạt màu đỏ, và một nắm có 50 hạt.

1. Số hạt đỏ nào hay gặp nhất, và nó đến trong khoảng bao nhiêu trên 100 nắm?
2. Ước lượng nào ứng với 9 hạt đỏ? Nó quá cao hay quá thấp?
3. Trong khoảng bao nhiêu trên 100 nắm thì ước lượng nằm ngoài 150 đến 250?
:::

::: exercise exr:l5-13-seven-back {level=1 kind=estimation}
Bạn nghĩ rằng một cái ao có khoảng 500 con cá. Một người có giấy phép đã đánh dấu 50 con.

1. Lần bắt thứ hai phải lớn bao nhiêu để bạn chờ đợi mười con có dấu trong đó?
2. Thật ra cái ao có 1 500 con cá. Bây giờ bạn chờ đợi bao nhiêu con có dấu trong lần bắt ở phần 1?
:::

::: exercise exr:l5-13-cup-of-six {level=2 kind=derivation}
Một cái cốc có sáu hạt đậu, ba hạt có dấu. Một nắm lấy ba hạt.

1. Có tất cả bao nhiêu nắm? Bao nhiêu nắm có 0, 1, 2 và 3 hạt có dấu?
2. Tính ước lượng Chapman cho mỗi trường hợp trong bốn trường hợp.
3. Tính trung bình trên mọi nắm.
:::

::: exercise exr:l5-13-nothing-marked {level=2 kind=data}
Bạn đánh dấu 30 hạt cườm, lấy 30 hạt, và không hạt nào màu đỏ. Mọi cái lọ có từ 275 hạt trở lên cho một nắm như thế ít nhất 2,5 lần trên 100.

1. Quy tắc đơn giản nói gì, và quy tắc Chapman nói gì?
2. Câu trả lời trung thực là gì? Bạn làm gì tiếp theo?
:::

::: exercise exr:l5-13-two-marks {level=2 kind=computation}
Một giáo trình kể về 500 con bọ cánh cứng, mỗi con mang hai dấu, A và B [@krebs2021]. Trong số những con trở lại, 127 con có cả hai dấu, 23 con chỉ có dấu A và 6 con chỉ có dấu B.

1. Tỉ lệ nào trong số những con còn dấu B đã mất dấu A?
2. Tỉ lệ nào trong số những con còn dấu A đã mất dấu B?
3. Nếu mỗi con chỉ mang dấu B, thì ước lượng sẽ trật bao nhiêu, và về phía nào?
:::

::: exercise exr:l5-13-two-pairs {level=2 kind=data}
Đây là hai trong 28 cặp người đi của @ev:l5-13-stakes [@mrds2025]. Số cọc thật là 150.

| Cặp | Người thứ nhất thấy | Người thứ hai thấy | Cả hai thấy |
| --- | --- | --- | --- |
| 1 và 8 | 81 | 84 | 63 |
| 4 và 7 | 51 | 54 | 36 |

1. Tính ước lượng Chapman cho mỗi cặp.
2. Mỗi cặp cùng nhau thấy bao nhiêu cọc, trong một danh sách hay trong cả hai?
3. Mỗi ước lượng thêm được gì, và nó vẫn còn thiếu gì?
:::

::: exercise exr:l5-13-divide-first {level=2 kind=computation}
Một cái ao với số liệu tự đặt có 100 con cá gần bờ và 100 con giữa đám rễ. Lần kéo lưới thứ nhất bắt 30 con gần bờ và 10 con giữa đám rễ, và tất cả được đánh dấu. Lần thứ hai lại bắt 30 và 10 con. Đúng như chờ đợi, 9 trong 30 con và 1 trong 10 con có dấu.

1. Gộp mọi con cá lại và dùng quy tắc đơn giản.
2. Dùng quy tắc đơn giản riêng cho phần gần bờ và phần giữa đám rễ, rồi cộng hai kết quả.
3. Giải thích sự khác nhau trong hai câu.
:::

::: exercise exr:l5-13-your-own-count {level=3 kind=context}
Hãy lập kế hoạch cho một cuộc đếm mà không bắt hay chạm vào con vật nào: thạch sùng trong ngõ phố, cò theo sau máy cày ở làng, hay ốc sên trên tường vườn. Hãy nói bạn đếm gì, bạn tìm ra tỉ lệ bỏ sót bằng cách nào, giả định nào làm bạn lo nhất và nó đẩy về phía nào. Thêm dòng về an toàn.
:::

::: exercise exr:l5-13-the-missing-part {level=3 kind=derivation}
Hãy quay lại Bước 5 trong chứng minh của @prop:l5-13-chapman-unbiased, và cho $M + C$ nhỏ hơn $N$.

1. Có bao nhiêu nắm lớn $C + 1$ hạt không có hạt đỏ nào?
2. Chứng tỏ rằng trung bình của ước lượng Chapman thấp hơn $N$ một lượng bằng $(C+1)\binom{N-M}{C+1}$ chia cho $\binom{N}{C}$.
3. Thử điều này với 5 hạt đậu, 2 hạt có dấu và nắm 2 hạt, và với 10 hạt đậu, 3 hạt có dấu và nắm 3 hạt.
:::

::: exercise exr:l5-13-deaths-and-births {level=3 kind=computation}
Một cái ao có $N$ con cá, và $M$ con trong đó có dấu. Giữa hai lần bắt, một tỉ lệ của mọi con cá chết, có dấu và không dấu như nhau. Rồi cá mới đến. Hãy dùng các tỉ lệ chờ đợi và quy tắc đơn giản.

1. Lấy 200 con cá, 40 con có dấu. Một phần tư chết, và 50 con đến. Ước lượng là bao nhiêu?
2. Làm như thế khi một nửa số cá chết và 50 con đến.
3. Chứng tỏ rằng phần chết biến mất khỏi ước lượng, và cú đẩy chỉ đến từ số con mới so với số con sống sót.
:::

::: exercise exr:l5-13-the-news {level=3 kind=context}
Một mẩu tin tự đặt viết: "Hồ có đúng 12 467 con cá chép. Các nhà khoa học đánh dấu 400 con cá chép ở bến thuyền vào tháng 5. Vào tháng 10 họ kéo lưới được 374 con ở cùng chỗ ấy, và 12 con trong đó có dấu. Đàn cá đã tăng 39 phần trăm, vì một ước lượng năm 2019 cho 9 000 con."

1. Kiểm tra con số 12 467 và tính ước lượng Chapman cùng khoảng thô của nó.
2. Tìm bốn điều trong đoạn tin mà bạn không chấp nhận. Cho biết hướng của cú đẩy với hai điều trong đó.
:::

::: exercise exr:l5-13-split-the-work {level=3 kind=estimation}
Một nhóm có thể xử lí tất cả 800 con cá, tính cả lần bắt thứ nhất và thứ hai. Hồ có khoảng 4 000 con.

1. Bạn chờ đợi bao nhiêu con bắt lại với 400 và 400? Với 200 và 600? Với 100 và 700?
2. Cách chia nào tốt nhất, và vì sao?
3. Độ trật thường gặp, tính theo tỉ lệ của sự thật, là khoảng 1 chia cho căn bậc hai của số con bắt lại. Điều gì xảy ra với nó khi nhóm được xử lí số cá gấp đôi?
:::
