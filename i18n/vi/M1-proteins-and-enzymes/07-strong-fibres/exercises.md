---
title: Bài tập
source: content/M1-proteins-and-enzymes/07-strong-fibres/exercises.md
source_hash: "8cd27b46"
translator: agent:m1-ch07
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ. Bài nào dùng số đặt ra thì có nói rõ.

::: exercise exr:m1-07-which-fibre {level=1 kind=context}
Ba đoạn của những chuỗi đặt ra: (a) GPAGEKGPSGLP, (b) LEKLEEKLKELE, (c) GAGSGAGAGSGA. Đoạn nào trông giống collagen, đoạn nào giống keratin và đoạn nào giống tơ? Hãy nêu mẫu lặp mà bạn đã dùng.
:::

::: exercise exr:m1-07-hang-a-person {level=1 kind=computation}
Một người \qty{70}{kg} treo yên trên một sợi dây tròn. Mặt cắt của dây phải lớn bao nhiêu, và dây dày bao nhiêu,

1. khi nó là gân và chịu được \qty{100}{MPa};
2. khi nó là tơ và chịu được \qty{400}{MPa};
3. khi nó là gel gelatin của Mục 1 và chịu được \qty{0.006}{MPa}?
:::

::: exercise exr:m1-07-three-lengths {level=1 kind=computation}
Một chuỗi có 300 gốc. Nó dài bao nhiêu khi là một xoắn alpha, khi là một sợi của collagen và khi là một sợi của tơ? Hãy lấy \qty{0.15}{nm}, \qty{0.286}{nm} và \qty{0.349}{nm} cho mỗi gốc. Thứ nào trong ba thứ dài thêm được nhiều nhất khi bị kéo?
:::

::: exercise exr:m1-07-bonds-of-a-rope {level=2 kind=data}
Bảng này có mười dòng trong bộ dữ liệu của chương, cho chuỗi B của mục 1CAG. Nó cho khoảng cách từ nitrogen của glycine hoặc alanine đến oxygen gần nhất của một chuỗi bên cạnh có thể nhận liên kết.

| Gốc | 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Loại | Gly | Gly | Gly | Gly | Ala | Gly | Gly | Gly | Gly | Gly |
| Khoảng cách tính bằng nm | 0,401 | 0,290 | 0,297 | 0,286 | 0,431 | 0,466 | 0,294 | 0,275 | 0,276 | 0,252 |

1. Hãy tính là có liên kết hydrogen khi khoảng cách nhiều nhất là \qty{0.35}{nm}. Những gốc nào không có?
2. Khoảng cách trung bình của các gốc còn lại là bao nhiêu?
3. Trong các chuỗi A và C, glycine ở chỗ 18 được buộc, ở 0,279 và \qty{0.277}{nm}. Tổn hại do một alanine lan xa đến đâu dọc theo dây bện?
:::

::: exercise exr:m1-07-list-of-changes {level=2 kind=data}
Trong các gia đình có bệnh xương thuỷ tinh, 832 thay đổi ở hai gene collagen đã được thu thập. Ở 682 thay đổi, một glycine của dây bện bị thay, còn 150 thay đổi làm rối cách bản tin được cắt và nối [@marini2007].

1. Các thay đổi ở glycine chiếm phần nào?
2. Cứ ba gốc thì có một glycine. Giả sử các thay đổi rơi vào mọi chỗ của dây bện với tần số như nhau. Bao nhiêu phần của mọi sự thay thế sẽ rơi vào glycine?
3. Con số thứ nhất lớn hơn nhiều. Hãy nêu lí do. Hãy nghĩ đến những người không có trong danh sách.
:::

::: exercise exr:m1-07-another-rod {level=2 kind=computation}
Một loại collagen đặt ra có những thanh dài \qty{250}{nm}. Chúng cũng lệch nhau \qty{67}{nm}.

1. Sau bao nhiêu bước thì thanh kế tiếp của hàng có thể bắt đầu?
2. Khe và phần chồng trong mỗi bước dài bao nhiêu?
3. Bạn gặp bao nhiêu thanh khi cắt ngang phần chồng, và bao nhiêu khi cắt ngang khe?
:::

::: exercise exr:m1-07-one-end {level=2 kind=estimation}
Rene Svensson và cộng sự theo dõi các thớ trong gân người qua nhiều ảnh. Trong \qty{67.5}{mm} thớ, cộng mọi đoạn lại, họ tìm thấy một đầu mút duy nhất [@svensson2017].

1. Mỗi thớ có hai đầu. Trung bình một thớ dài bao nhiêu, nếu bạn tin hẳn vào kết quả này?
2. Bạn chờ đợi bao nhiêu đầu trong \qty{67.5}{mm} nếu mọi thớ đều dài \qty{10}{mm}?
3. Câu trả lời của phần 1 chắc chắn đến đâu?
:::

::: exercise exr:m1-07-cold-fish {level=2 kind=data}
Bảng này cho phần hydroxyproline trong collagen của bảy loài vật, và nhiệt độ mà ở đó dây bện của nó rời ra [@yuan2026].

| Loài vật | Hydroxyproline tính bằng phần trăm | Nhiệt độ tính bằng °C |
| --- | --- | --- |
| bê | 9,4 | 38,2 |
| lợn | 10 | 36,3 |
| sứa | 2,9 | 30,8 |
| ếch bò | 5,4 | 30,3 |
| cá hồi | 7,7 | 19 |
| cá tuyết | 4,0 | 18,3 |
| cá băng Nam Cực | 4,5 | 6 |

1. Hãy vẽ nhiệt độ theo hydroxyproline.
2. Một cuốn sách viết: "Càng nhiều hydroxyproline, collagen càng chịu được nóng." Những loài nào hợp với câu ấy, và những loài nào không?
3. Trong trình tự còn điều gì khác có thể quan trọng?
:::

::: exercise exr:m1-07-enzyme-in-a-tube {level=2 kind=context}
Prolyl 4-hydroxylase được cho vào một ống nghiệm cùng với một peptide có proline, với sắt, oxygen và 2-oxoglutarate, và *không* có vitamin C.

1. Hãy phác xem số nhóm OH tăng theo thời gian thế nào.
2. Sau mười phút, vitamin C được thêm vào. Đường cong làm gì?
3. Trong ống thứ hai, peptide bị bỏ ra ngay từ đầu. Ở đó, trước khi đứng yên, một enzyme quay được nhiều lượt hơn hay ít lượt hơn?
:::

::: exercise exr:m1-07-scar-again {level=3 kind=context}
Hãy lập lại kế hoạch cho thí nghiệm của Bourne, với cùng câu hỏi và với những gì bạn biết về đối chứng, ngẫu nhiên và làm mù từ Tập F4. Hãy nói bạn cần những nhóm nào, các con vật vào nhóm bằng cách nào, ai được biết điều gì, bạn đo gì ngoài tải trọng, và kế hoạch có thể trả lời điểm còn bỏ ngỏ của @ev:m1-07-scar-weights ra sao. Hãy nói cả cách bạn dùng ít con vật nhất có thể.
:::

::: exercise exr:m1-07-change-one-place {level=2 kind=context}
Trong đoạn LAQIQEM của keratin 14, các chỗ là a đến g.

1. Một thay đổi đặt lysine vào chỗ d, một thay đổi khác đặt lysine vào chỗ f. Thay đổi nào hại cuộn xoắn hơn?
2. Thay đổi thứ ba đặt proline vào chỗ c. Proline không có điện tích, và chỗ c không nằm trong dải. Vì sao nó có thể là thay đổi tệ nhất trong ba?
:::

::: exercise exr:m1-07-every-eleven {level=2 kind=derivation}
Trong một xoắn đặt ra với 3,6 gốc một vòng, các gốc kị nước trở lại sau mỗi 11 gốc chứ không phải sau mỗi 7.

1. Dải dời đi bao nhiêu độ trong một nhóm, và về phía nào?
2. Sau bao nhiêu nhóm và bao nhiêu nanômét thì nó đi được một lượt vòng quanh?
3. Hai xoắn như thế quấn về phía nào?
:::

::: exercise exr:m1-07-count-sulfur {level=1 kind=computation}
Keratin 31 của tóc có 25 cysteine trong 416 gốc, keratin 85 của tóc có 27 trong 507, và keratin 14 của da có 6 trong 472.

1. Hãy cho mỗi số dưới dạng số cysteine trên 100 gốc.
2. Nhiều nhất có bao nhiêu cầu disulfide xuất phát từ một chuỗi keratin 31 nếu mỗi cầu đi sang một chuỗi khác? Và nếu mỗi cầu nối hai chỗ của cùng một chuỗi?
:::

::: exercise exr:m1-07-wet-and-dry {level=2 kind=data}
Yang Yu và cộng sự kéo tóc ở hai tốc độ [@yu2017]. Trong phép thử chậm, chiều dài tăng 0,01 phần trăm mỗi giây, và sợi tóc đứt ở \qty{152}{MPa}. Trong phép thử nhanh, nó tăng 100 phần trăm mỗi giây, và sợi tóc đứt ở \qty{267}{MPa}. Trong các phép thử nhanh, tóc khô bắt đầu giãn hẳn ở \qty{149}{MPa} và tóc ướt ở \qty{54}{MPa}.

1. Phép thử nhanh nhanh gấp bao nhiêu lần, và sợi tóc bền gấp bao nhiêu lần?
2. Những dây buộc nào bên trong sợi tóc có thể cần thời gian để buông ra?
3. Bạn chải tóc ướt đang bị rối. Hãy dùng các con số để nói điều gì xảy ra, và vì sao.
:::

::: exercise exr:m1-07-silk-from-a-flask {level=3 kind=context}
Một công ty đưa gene của một loại tơ nhện vào vi khuẩn. Vi khuẩn làm ra đúng chuỗi ấy, và nó được hoà tan trong nước trong một cái bình. Những sợi tơ đầu tiên yếu.

1. Vì sao có đúng trình tự vẫn chưa đủ?
2. Hãy nêu bốn thứ trong tuyến của con tằm mà bạn sẽ bắt chước, theo thứ tự chất lỏng gặp chúng.
3. Với một thứ trong đó, hãy lập kế hoạch cho một phép thử có đối chứng cho biết nó có quan trọng không.
:::
