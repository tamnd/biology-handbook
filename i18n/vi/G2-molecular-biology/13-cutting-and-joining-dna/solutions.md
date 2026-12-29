---
title: Lời giải
source: content/G2-molecular-biology/13-cutting-and-joining-dna/solutions.md
source_hash: "71fba65f"
translator: agent:g2-ch13
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:g2-13-ready
1. 5'-TGATCC-3'. Hai mạch chạy ngược chiều nhau, nên bạn đọc các chữ bạn ghép từ bên phải.
2. $4^6 = 4096$.
3. Trong một vi khuẩn. DNA đi vào, và phần lớn protein ở lại bên ngoài.
4. Trung tâm hoạt động. Chỉ một phân tử lọt vừa vào đó mới được giữ đúng chỗ.
5. Các cầu sulfur, tức liên kết disulfide, giữa hai cặp cysteine.
:::

## Tự kiểm

::: answer chk:g2-13-palindromes
GGATCC và AAGCTT là đối xứng. Mạch kia của chúng đọc giống hệt. Mạch kia của GATTAC là GTAATC, và của GGAACC là GGTTCC, nên hai trình tự này không đối xứng.
:::

::: answer chk:g2-13-lost-partner
Ở mỗi lần sao chép, mạch mới không được ghi dấu. Sau hai vòng, một phần DNA không còn dấu trên cả hai mạch, enzyme cắt nó, và các tế bào chết. Trong trường hợp kia, tế bào sống. Nó có dấu mà không có kéo, nên phage vào được tự do.
:::

::: answer chk:g2-13-third-lane
Một số vòng chỉ bị một enzyme cắt, hoặc không phải mọi vị trí đều kịp bị cắt. Các vòng này cho DNA thẳng dài 4 361. Các vòng khác cho hai đoạn.
:::

::: answer chk:g2-13-fit
Chúng bắt cặp, vì GATC đối xứng. Chỗ đã nối đọc là GGATCT. Đó không phải GGATCC, nên BamHI không cắt nó. BglII cũng không cắt nó.
:::

::: answer chk:g2-13-why-ligase
Không có ligase thì các đoạn rời ra. Bốn cặp không giữ nổi ở \qty{37}{°C}. Có ligase thì khung của hai mạch đã khép kín, và DNA vẫn nguyên.
:::

::: answer chk:g2-13-other-gene
PstI cắt bên trong *bla*. Tế bào chết với ampicillin và sống với tetracycline.
:::

::: answer chk:g2-13-which-question
(a) hỏi điều gì có thể xảy ra. (b) hỏi ai quyết định. (c) hỏi bao nhiêu rủi ro thì chấp nhận được.
:::

::: answer chk:g2-13-methionine
Nó sẽ cắt cả hormone, thành một đoạn 7 và một đoạn 18 amino acid. Có thể dùng một enzyme cắt ở một chỗ khác mà hormone không có. Trypsin chẳng hạn chỉ cắt sau lysine và arginine (Tập M1).
:::

::: answer chk:g2-13-scale-of-a-tube
Một mol vòng nặng $4361 \times 650 = 2.83 \times 10^{6}$ gam. Vậy có $10^{-6}/(2.83 \times 10^{6}) = 3.53 \times 10^{-13}$ mol. Nhân với $\const{N_A}$, ta được khoảng $2.1 \times 10^{11}$ vòng.
:::

::: answer chk:g2-13-recall
1. Tế bào chủ gắn nhóm methyl vào các vị trí của chính nó, và enzyme của nó không cắt ở đó.
2. Nó gồm hai nửa như nhau, và mỗi nửa gặp cùng những chữ ấy.
3. Tấm lưới của gel giữ một đoạn dài lại nhiều hơn.
4. Ba và bốn.
5. Nó đóng khung của mạch giữa một nhóm hydroxyl 3' và một phosphate 5'.
6. Các tế bào của nó sống với ampicillin và chết với tetracycline.
7. Hoãn hai loại thí nghiệm cho tới khi hiểu rõ mối nguy hơn, và mở một cuộc họp.
8. Nằm trong một protein dài thì chuỗi không bị phân giải. Cắt được nguyên vẹn vì không chuỗi nào có methionine.
9. Tỉ lệ thể tái tổ hợp trong đời con. Bản đồ của chương này tính bằng cặp base.
10. Đầu 5' và đầu 3'. Đơn vị mới gắn vào đầu 3'.
:::

## Các bài toán

::: answer exr:g2-13-find-the-sites
1. GAATTC bắt đầu ở chữ 3 và 31, AAGCTT ở 13 và GGATCC ở 22.
2. 3, 28 và 9.
3. 3, 10, 9, 9 và 9.
4. Mỗi vị trí cắt đều đối xứng. Nó đứng ở đâu trên một mạch thì cũng đứng ở đó trên mạch kia.
:::

::: solution exr:g2-13-find-the-sites
Mỗi nhát cắt nằm sau chữ thứ nhất của vị trí, tức sau các chữ 3, 13, 22 và 31. Lấy 0 và 40 làm hai đầu, các hiệu là các độ dài. Chúng cộng lại bằng 40, và đó là phép thử của bạn.
:::

::: answer exr:g2-13-expected-sites
1. 256, 4 096 và 65 536 chữ.
2. Khoảng 18 000, 1 100 và 70.
3. Khoảng 17. Tỉ lệ G và C nâng nó lên khoảng 23, gần với 22 vị trí có thật.
:::

::: solution exr:g2-13-expected-sites
Xác suất của một từ $k$ chữ là $(1/4)^k$, và số vị trí là độ dài của DNA nhân với xác suất này. Với HaeIII, $4361/256 = 17.0$. Khi G và C cộng lại là 53,7 phần trăm, mỗi chữ trong hai chữ ấy có xác suất 0,2685. Khi đó $0.2685^4 \times 4361 = 22.7$.
:::

::: answer exr:g2-13-a-band-between
1. Khoảng 5 500 cặp base.
2. Người bạn sai. Độ dài nằm ở giữa hai giá trị, thậm chí gần 4 361 hơn một chút.
:::

::: solution exr:g2-13-a-band-between
Một chia cho quãng đường là 0,05435, 0,03968 và 0,04695. Đoạn chưa biết nằm ở $(0.04695 - 0.03968)/(0.05435 - 0.03968) = 0.496$ của đường đi từ 4 361 tới 6 682. Điều này cho $4361 + 0.496 \times 2321 = 5512$. Gel không chính xác tới những chữ số cuối, nên hãy viết 5 500.
:::

::: answer exr:g2-13-four-tubes
1. Không có vòng nào mang đoạn khách. 2. Hầu như không có đốm nào. 3. Nhiều đốm, và tất cả mang vòng cũ. 4. Một đĩa đầy tế bào, trong đó không ai tìm ra được tế bào đúng.
:::

::: solution exr:g2-13-four-tubes
1. AATT không bắt cặp với TGCA. Vòng tự khép lại.
2. Các đầu rời ra khi ấm lên, và các tế bào nhận những đoạn hở. Một số ít tế bào khép được một vòng bằng ligase của chính chúng.
3. Các vòng nguyên vào tế bào dễ dàng. Tế bào có tính kháng, nhưng chẳng có gì được nối.
4. Không có thuốc thì cả những tế bào không có vòng cũng mọc, và chúng chiếm phần lớn áp đảo.
:::

::: answer exr:g2-13-from-one-ring
1. Khoảng 38. 2. Khoảng 33 hoặc 34. 3. Khoảng 19 giờ và 17 giờ.
:::

::: solution exr:g2-13-from-one-ring
$\log_2(2.1 \times 10^{11}) = 37.6$. Với 20 vòng trong mỗi tế bào, chỉ cần $1.05 \times 10^{10}$ tế bào, và $\log_2$ của số này là 33,3. Nhân với nửa giờ, ta được 18,8 và 16,6 giờ. Số vòng trong mỗi tế bào gấp hai mươi lần chỉ tiết kiệm được chừng bốn lần nhân đôi.
:::

::: answer exr:g2-13-second-puzzle
1. HindIII nằm cách PstI 779, và SalI nằm xa thêm 622 về cùng phía, tức cách PstI 1 401.
2. 2 960, 779 và 622.
3. Bản đồ có thứ tự PstI, HindIII, SalI theo chiều kim đồng hồ. Ảnh gương cũng khớp với bảng.
:::

::: solution exr:g2-13-second-puzzle
Tính từ PstI, HindIII nằm cách 779 và SalI cách 1 401, mỗi cái ở một trong hai phía. Nếu cùng phía, HindIII và SalI cách nhau $1401 - 779 = 622$, và số này có trong bảng. Nếu khác phía, chúng sẽ cách nhau $779 + 1401 = 2180$, và số này không có. Kiểm tra: $2960 + 779 + 622 = 4361$.
:::

::: answer exr:g2-13-map-of-a-line
1. Tính từ đầu trái: B ở 2 000 và E ở 3 500.
2. 4 500, 3 500 và 2 000.
3. Có. Chỉ cắt bằng B, và xem đoạn mang dấu dài 2 000 hay 8 000.
:::

::: solution exr:g2-13-map-of-a-line
Đặt E ở 3 500 tính từ bên trái. B nằm cách đầu trái 2 000 hoặc cách đầu phải 2 000. Nếu ở bên trái, các đoạn là 2 000, 1 500 và 6 500, như trên gel. Nếu ở bên phải, chúng là 3 500, 4 500 và 2 000. Một dấu ở một đầu loại bỏ được ảnh gương, vì hai đầu không còn giống nhau.
:::

::: answer exr:g2-13-a-loose-site
1. GTCGAC, GTCAAC, GTTGAC và GTTAAC.
2. GTCGAC và GTTAAC. 3. $1/1024$, vậy một vị trí trong 1 024 chữ. 4. Đầu bằng.
:::

::: solution exr:g2-13-a-loose-site
Y và R mỗi cái cho hai lựa chọn, nên có bốn từ. GTCAAC và GTTGAC không đối xứng, nhưng mỗi từ là mạch kia của từ còn lại, nên enzyme tìm thấy vị trí trên cả hai mạch. Xác suất là $(1/4)^4 \times (1/2)^2 = 1/1024$. Một nhát cắt ở chính giữa cả hai mạch không để lại bậc nào.
:::

::: answer exr:g2-13-read-the-patent
1. 1,2, 1,2 và 8,1.
2. Khoảng 44 và khoảng 5.
3. Ligase nâng tính kháng kép lên tám lần nhưng chỉ nâng việc nhận từng tính kháng lên 1,2 lần. Và trên gel, một vòng chứa các đoạn của cả hai.
:::

::: solution exr:g2-13-read-the-patent
$12000/10000 = 1.2$, $1300/1100 = 1.18$ và $570/70 = 8.1$. $570/1300 = 0.44$ và $570/12000 = 0.05$. pSC101 bị mở ở một chỗ và dễ khép lại, nên phần lớn tế bào kháng tetracycline mang nó như cũ. pSC102 rã thành ba đoạn. Đoạn có tính kháng chỉ được sao chép nếu nó có được một điểm khởi đầu sao chép, và việc nối với pSC101 cho nó điều ấy.
:::

::: answer exr:g2-13-guest-in-bla
1. Các dòng 2 và 5. 2. Dòng 1 mang pBR322 đã tự khép lại. Dòng 3 không mang vòng nào. 3. Gene *tet* có thể đã hỏng do một đột biến. 4. Cắt vòng bằng PstI và đọc gel.
:::

::: solution exr:g2-13-guest-in-bla
PstI nằm trong *bla*, nên một đoạn khách ở đó làm mất tính kháng ampicillin và để yên tính kháng kia. Với dòng 4, hãy lấy vòng ra và cắt nó bằng PstI. Nếu có một vạch ở 4 361, trong vòng không có đoạn khách, và *tet* có một thay đổi nhỏ. Nếu một vạch ngắn hơn, một phần của vòng đã mất. Ở dòng 2, PstI cho 4 361 và thêm một vạch nữa, đoạn khách.
:::

::: answer exr:g2-13-write-a-gene
1. 64 cách. 2. Chẳng hạn 5'-ATGTTCGTTAACCAGCAC-3'. 3. 5'-GTGCTGGTTAACGAACAT-3'. 4. Một codon dừng.
:::

::: solution exr:g2-13-write-a-gene
F, N, Q và H mỗi cái có hai codon và V có bốn: $2 \times 4 \times 2 \times 2 \times 2 = 64$. Mạch đọc là ATG cho methionine, rồi TTC, GTT, AAC, CAG, CAC. Để có mạch kia, hãy lấy các chữ bạn ghép từ phải sang trái.
:::

::: answer exr:g2-13-small-share
1. 2,0 phần trăm. 2. Khoảng 2 g. 3. Khoảng 0,4 g. 4. Vì phần lớn thứ tế bào làm ra là phần trước, và phần này bị bỏ đi.
:::

::: solution exr:g2-13-small-share
$21/(1024 + 1 + 21) = 0.020$. Trong 100 g, phần này là 2,0 g, và 20 phần trăm của nó là 0,4 g. Một phần trước chỉ dài bằng nửa sẽ làm phần của chuỗi A tăng gần gấp đôi. Lượng thu được thật thấp hơn, vì mỗi bước tinh sạch làm mất một ít.
:::

::: hint exr:g2-13-a-library
Một dòng thiếu đoạn ấy với xác suất $1 - f$. Các dòng được rút lần lượt và không phụ thuộc nhau. Với phần 2, hãy lấy logarit hai vế.
:::

::: answer exr:g2-13-a-library
1. Cả $N$ dòng đều phải thiếu nó, và các xác suất độc lập nhân với nhau: $(1 - f)^N$.
2. $N = \ln 0.05/\ln(1 - f)$. Với $f = 1/1122$, đó là khoảng 3 360 dòng, gấp ba lần số đoạn có mặt.
3. $1 - (1 - 1/1122)^{1122} = 0.63$.
4. Chẳng hạn: gene có thể có một vị trí cắt bên trong, nên không đoạn nào chứa trọn nó. Đoạn ngắn và đoạn dài không vào vòng dễ như nhau. Một số vòng không có đoạn khách.
:::

::: hint exr:g2-13-your-own-map
Hãy chép năm chữ đầu thêm một lần vào cuối tệp trước khi bạn tìm từ sáu chữ. Với phần 4, hãy dùng số vị trí chờ đợi, khoảng 1,06, và nhớ lại xác suất không có sự kiện nào khi chỉ chờ đợi vài sự kiện (Poisson).
:::

::: answer exr:g2-13-your-own-map
1. Một vị trí GAATTC. Tệp kết thúc bằng GAA và bắt đầu bằng TTC, nên vị trí này vắt qua chỗ cuối tệp và một phép tìm đơn giản không thấy gì.
2. Nối các chữ cuối với các chữ đầu, như ở phần gợi ý.
3. 22 đoạn. Dài nhất là 587, 540 và 502, ngắn nhất là 18, 11 và 8, và tất cả cộng lại là 4 361.
4. Chẳng hạn AGATCT, CTCGAG hoặc GGTACC. Khi chờ đợi 1,06 vị trí, xác suất không có vị trí nào là $e^{-1.06} = 0.35$. Vậy khoảng 22 trong 64 trình tự đối xứng sẽ vắng mặt. Trong vòng này, 30 trình tự vắng mặt.
:::

::: hint exr:g2-13-who-is-missing
Những chỗ nên tìm: danh sách thành viên, giấy mời, biên bản. Với danh sách thứ hai, hãy đi theo sản phẩm từ nơi nó được làm ra tới nơi nó kết thúc.
:::

::: answer exr:g2-13-who-is-missing
Không có một câu trả lời duy nhất. Một trang tốt nêu tên quyết định và ngày của nó, cho nguồn của danh sách những người có mặt, và không trộn lẫn ba câu hỏi. Nó nói người khách mới *biết* gì mà những người khác không biết, chứ không chỉ nói rằng họ vắng mặt. Hãy đọc nó cho một người có ý kiến ngược lại, và ghi lại lời họ nói.
:::
