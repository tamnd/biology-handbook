---
title: Bài tập
source: content/G2-molecular-biology/07-the-genetic-code/exercises.md
source_hash: "da6c5b40"
translator: agent:g2-ch07
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ. Bạn được dùng bánh xe của @fig:g2-07-wheel trong mọi bài.

::: exercise exr:g2-07-translate-by-hand {level=1 kind=context}
Một thông điệp ngắn là 5'-CCAUGGCUUGUGAAUAGGC-3'.

1. Tìm AUG đầu tiên và dịch từ đó đến chỗ dừng.
2. Viết mạch mã hoá của DNA, từ 5' đến 3'.
3. Viết mạch kia của DNA, cũng từ 5' đến 3'.
:::

::: exercise exr:g2-07-alphabet-of-three {level=1 kind=computation}
Giả sử RNA có ba loại base và protein có 20 loại amino acid. Một từ phải dài ít nhất bao nhiêu chữ, và còn dư bao nhiêu từ sau khi mỗi nghĩa trong 21 nghĩa đã có một từ?
:::

::: exercise exr:g2-07-signs-on-a-list {level=1 kind=context}
Trong một gene của phage, mỗi dấu cộng thêm một chữ và mỗi dấu trừ bớt một chữ. Các lỗi nằm gần nhau, và không có codon dừng nào trong những từ bị lệch. Với mỗi tổ hợp, hãy nói gene có thể hoạt động không.

1. Một cộng và một trừ.
2. Hai cộng và một trừ.
3. Ba trừ.
4. Bốn cộng và một trừ.
5. Hai cộng và hai trừ.
:::

::: exercise exr:g2-07-controls-of-poly-u {level=1 kind=context}
Hãy ghép mỗi mối ngờ về thí nghiệm với poly(U) với cái ống trả lời nó: không có RNA; các khối đơn lẻ (UMP, UDP, UTP); poly(A); không có ribosome; một enzyme cắt DNA.

1. "RNA dài nào cũng sẽ làm được như thế."
2. "Tiếng kêu đến từ những chuỗi mà vi khuẩn đã làm dở."
3. "Trong các cục có phenylalanine đánh dấu dính vào protein cũ, và chẳng cần ribosome."
4. "Dịch ấy làm protein từ các gene của vi khuẩn, còn poly(U) chỉ đánh thức nó."
5. "Chỉ cần U rời là đủ."
:::

::: exercise exr:g2-07-random-copolymer {level=2 kind=computation}
Một enzyme nối U và G theo thứ tự ngẫu nhiên, từ một hỗn hợp bịa ra có ba U cho mỗi G.

1. Tính tỉ lệ của mỗi từ trong tám từ.
2. Bạn chờ đợi những amino acid nào, và với lượng bao nhiêu, nếu đặt phenylalanine bằng 100?
3. Năm 1962 chưa ai có bánh xe. Từ một kết quả như thế có thể biết được gì về từ gọi cysteine, và không thể biết được gì?
:::

::: exercise exr:g2-07-the-missing-chain {level=2 kind=data}
Hai đoạn lặp ba chữ đã được thử. (AUC) lặp đi lặp lại cho ba loại chuỗi: chỉ isoleucine, chỉ serine và chỉ histidine. (GUA) lặp đi lặp lại cho hai loại: chỉ valine và chỉ serine.

1. Viết ba từ của mỗi đoạn lặp.
2. Gán cho mỗi từ của đoạn lặp thứ nhất amino acid của nó. Câu trả lời nào của bạn cần đến bánh xe?
3. Vì sao đoạn lặp thứ hai chỉ cho hai loại chuỗi?
:::

::: exercise exr:g2-07-the-second-stop {level=2 kind=context}
Những thể đột biến loại thứ hai dừng ở cùng một chỗ của alkaline phosphatase. Khi enzyme trở lại, có sáu amino acid ở chỗ này: Ser, Tyr, Leu, Glu, Gln và Lys. Không bao giờ có tryptophan.

1. Những từ nào cách một chữ cả với một từ gọi lysine lẫn với một từ gọi tyrosine?
2. Những từ nào trong số đó cũng cách một chữ với một từ gọi glutamic acid?
3. Còn lại từ nào, và vì sao việc thiếu tryptophan lại quan trọng?
:::

::: exercise exr:g2-07-three-frames {level=2 kind=data}
Hãy đọc thông điệp 5'-AUGCUAAUGACCGUUUAGCA-3' trong ba khung của nó. Khung nào không có từ dừng? Bạn sẽ chọn khung nào làm khung của một protein, và vì sao bạn có thể sai?
:::

::: exercise exr:g2-07-words-of-six {level=3 kind=derivation}
Năm 1961 các tác giả viết rằng một từ có ba chữ hoặc một bội số của ba.

1. Giả sử mỗi lỗi thêm hoặc bớt *hai* chữ và mỗi từ có sáu chữ. Hãy tính xem trong các tổ hợp sau, tổ hợp nào mọc được: cộng với trừ, cộng với cộng, ba cộng. So với kết quả.
2. Hãy đưa ra một quy tắc: với những $m$ nào (số chữ trong mỗi lỗi) và những $n$ nào (số chữ trong một từ) thì ba lỗi giống nhau hoạt động, còn một và hai lỗi thì không?
3. Những kết quả nào về sau trong chương này chỉ còn để lại $n = 3$?
:::

::: exercise exr:g2-07-two-genes-joined {level=3 kind=data}
Một mất đoạn DNA ở phage T4 lấy đi phần cuối của đoạn A của rII, phần đầu của đoạn B, và mọi thứ nằm giữa chúng. Gene nối liền này vẫn làm được việc của B. Bây giờ người ta thêm lỗi vào phần còn lại của A [@crick1961].

- Một lỗi do thuốc nhuộm, cộng hoặc trừ, trong A: B không còn hoạt động.
- Một cộng và một trừ cùng nằm trong A: B hoạt động.

1. Hãy giải thích cả hai kết quả bằng một ribosome đọc xuyên qua chỗ nối.
2. Bạn tiên đoán gì cho một dấu cộng trong A của một phage bình thường, ở đó A và B không nối liền?
3. Bạn tiên đoán gì cho một đột biến trong gene nối liền tạo ra UAG trong A? Và cho một đột biến đặt Val vào chỗ của Ala trong A?
:::

::: exercise exr:g2-07-mean-of-the-wait {level=3 kind=derivation}
Một văn bản có $k$ từ dừng trong $N$ từ có thể có. Mọi từ có xác suất như nhau, và một từ không cho biết gì về từ kế tiếp.

1. Chứng tỏ rằng xác suất để từ dừng đầu tiên là từ thứ $n$ bằng $\left(1 - \frac{k}{N}\right)^{n-1} \frac{k}{N}$.
2. Dùng lập luận của @sec:start-and-stop-words để chứng tỏ số trung bình là $N/k$.
3. Mã của trùng lông có một từ dừng, và mã của ti thể động vật có xương sống có bốn. Tính cả hai số trung bình.
4. Trong DNA thật có nhiều A và T, từ dừng gặp thường hơn hay ít hơn 3 trên 64? Hãy nhìn các chữ của ba từ ấy.
:::

::: exercise exr:g2-07-code-of-a-new-microbe {level=3 kind=context}
Người ta tìm thấy một sinh vật đơn bào mới trong một cái ao, và hệ gene của nó đã được đọc. Khi bạn dịch các gene của nó bằng bảng 1, phần lớn vỡ ra từng mẩu ở UGA.

1. Đưa ra ba cách giải thích. Một trong số đó phải không liên quan gì đến mã.
2. Với mỗi cách giải thích, hãy nói bạn chờ đợi thấy gì trong trình tự của nhiều gene.
3. Thiết kế một thí nghiệm trên một protein để quyết định giữa chúng. Nêu đối chứng.
:::

::: exercise exr:g2-07-your-own-record {level=3 kind=data}
Hãy mở bản ghi J01415.2 của DNA ti thể người trong European Nucleotide Archive. MT-CO2 bắt đầu ở base 7586 và có 684 base.

1. Dịch nó bằng bảng 1 và bằng bảng 2, 20 codon đầu thì làm bằng tay, phần còn lại thì dùng một công cụ dịch trực tuyến hoặc một chương trình của riêng bạn.
2. Đếm các codon UGA và UGG, AUA và AUG.
3. Viết ba câu cho một người bạn nói rằng gene này bị hỏng.
:::
